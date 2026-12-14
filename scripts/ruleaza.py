"""Punctul unic de pornire al rularilor (PROTOCOL 4.5; L17).

python scripts/ruleaza.py pilot
python scripts/ruleaza.py minipilot
python scripts/ruleaza.py principal

Ce face, in ordine:
  1. rezerva exclusiv experimentul (L17) si afiseaza modelul, faza si fisierele de iesire;
  2. verifica: cazurile si planul corespund generatoarelor; jurnalul existent e intact (o ultima linie incompleta
     se muta deoparte, L18); la rularea principala, si manifestul SHA256SUMS (L09), pilotul incheiat si proiectia
     costului sub plafon (L42);
  3. scrie linia de pornire a sesiunii (versiunile fisierelor, limitele, preturile, plafonul);
  4. trece prin plan, in ordinea lui, si ruleaza fiecare rulare fara rezultat (incercarea 1);
  5. la finalul sesiunii, reia o singura data rularile invalide (incercarea 2), cu aceeasi cerere (PROTOCOL 4.6);
  6. scrie linia de inchidere. Oprirea (Ctrl+C, plafon, eroare de configurare) lasa jurnalul consistent; o noua
     pornire continua de unde a ramas.
Coduri de iesire: 0 incheiat; 2 refuz la pornire; 3 eroare de configurare (cheie, cerere respinsa); 4 plafon.
"""
from __future__ import annotations

import argparse
import platform
import sys
import uuid
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import api  # noqa: E402
import comun as C  # noqa: E402
import construieste_date as G  # noqa: E402
import oracol  # noqa: E402
import plan as PL  # noqa: E402
import prompturi as P  # noqa: E402
import verifica as V  # noqa: E402

# Plafonul rularii principale se fixeaza inainte de inghetare la cel putin plafon_minim_principal() (maximul
# absolut x 1,25), cel mult 60 USD (L47); inghetarea refuza altfel. Regula de rezerva (PROTOCOL 4.6): daca rularea
# principala se opreste totusi la plafon, plafonul se ridica O SINGURA DATA la PLAFON_REZERVA_USD, cu tag nou.
PLAFON_USD = {"pilot": 3.0, "minipilot": 3.0, "principal": 34.0}     # principal: maximul absolut la 500 de tokeni x 1,25
PLAFON_MAXIM_USD = 60.0                                                 # L47
PLAFON_REZERVA_USD = 60.0
MARJA_PROIECTIE = 1.5                                                   # L42
MARJA_PLAFON = 1.25          # peste maximul absolut: reluarile rularilor invalide si rezervele apelurilor pierdute


def cost_maxim_absolut(faza: str = "principal") -> float:
    """Costul fazei daca FIECARE apel planificat ar atinge limita de tokeni, cu intrarea estimata acoperitor
    (rezerva din api.rezerva_apel). Cel mai rau caz posibil, fara reluari."""
    cazuri = C.incarca_cazuri(faza)
    return sum(api.rezerva_apel(api.cerere(C.CONSILIER, P.SYSTEM_CONSILIER,
                                           [{"role": "user", "content": PL.text_cerere(cazuri[x["caz"]], x["celula"])}]))
               for x in C.citeste_json(C.cale_plan(faza))["rulari"])


def plafon_minim_principal() -> float:
    """Plafonul minim al rularii principale: maximul absolut x 1,25, rotunjit in sus la 1 USD."""
    import math
    return float(math.ceil(cost_maxim_absolut("principal") * MARJA_PLAFON))


def proiectie_principal() -> dict:
    """Costul proiectat al rularii principale (L42): pe fiecare celula, cea mai scumpa rulare valida observata in
    pilot si mini-pilot, x numarul de rulari ale celulei, x 1,5. Celulele fara observatie primesc maximul general."""
    observat: dict[str, float] = {}
    for f in ("pilot", "minipilot"):
        for x in C.citeste_jsonl(C.cale_rulari(f)):
            if x.get("stare") == "VALIDA":
                observat[x["celula"]] = max(observat.get(x["celula"], 0.0), x["rezultat"]["cost"])
    if not observat:
        return {"total": None, "pe_celula": {}, "fara_observatie": list(C.CELULE)}
    maxim = max(observat.values())
    n = {cel: 0 for cel in C.CELULE}
    for x in C.citeste_json(C.cale_plan("principal"))["rulari"]:
        n[x["celula"]] += 1
    pe = {cel: n[cel] * observat.get(cel, maxim) * MARJA_PROIECTIE for cel in C.CELULE}
    return {"total": round(sum(pe.values()), 4), "pe_celula": {k: round(v, 4) for k, v in pe.items()},
            "fara_observatie": [c for c in C.CELULE if c not in observat]}


TAGURI_INGHETARE = ("v1.0-inghetat", "v1.1-inghetat")


def tag_pe_head() -> list[str] | None:
    """Tagurile de pe HEAD, daca radacina e o clona Git; None daca nu e (de exemplu, testele in folder temporar)."""
    import subprocess
    if not (C.ROOT / ".git").exists():
        return None
    try:
        r = subprocess.run(["git", "-C", str(C.ROOT), "tag", "--points-at", "HEAD"], capture_output=True, text=True,
                           timeout=30)
    except (OSError, subprocess.SubprocessError):
        return []
    return r.stdout.split() if r.returncode == 0 else []


def arhiveaza_pilotul() -> None:
    """Codex B1: la prima pornire a pilotului, cazurile si planul lui se copiaza in data/arhiva_pilot/."""
    arh = C.dosar_arhiva_pilot()
    if (arh / "plan_pilot.json").exists():
        return
    C.scrie_atomic(arh / "cazuri_pilot.json", C.cale_cazuri("pilot", generator=True).read_text(encoding="utf-8"))
    C.scrie_atomic(arh / "plan_pilot.json", C.cale_plan("pilot", generator=True).read_text(encoding="utf-8"))


def probleme_pornire(faza: str) -> list[str]:
    import raport_pilot as RP
    pb = []
    if C.citeste_json(C.cale_cazuri(faza, generator=True)) != G.construieste_set(C.set_cazuri(faza)):
        pb.append(f"{C.cale_cazuri(faza, generator=True).name} nu corespunde generatorului "
                  "(python scripts/construieste_date.py)")
    cale_plan = C.cale_plan(faza, generator=True)
    if not cale_plan.exists() or C.citeste_json(cale_plan) != PL.construieste_plan(faza):
        pb.append(f"{cale_plan.name} nu corespunde generatorului (python scripts/plan.py)")
    if faza == "pilot" and (C.dosar_arhiva_pilot() / "plan_pilot.json").exists() and not pb:
        if C.citeste_json(C.cale_plan("pilot")) != PL.construieste_plan("pilot"):
            pb.append("pilotul a rulat cu alt material sau alte texte: dupa corectura unica urmeaza mini-pilotul "
                      "(PROTOCOL 7.4), nu reluarea pilotului")
    if faza in ("minipilot", "principal"):                       # Codex I3: ordinea fazelor
        pb += [f"pilotul nu e incheiat: {m}" for m in V.faza_incheiata("pilot")]
        if not pb and RP.poarta_salvata() is None:
            pb.append("decizia portilor pilotului nu e salvata (python scripts/raport_pilot.py pilot)")
    if faza == "principal":
        pb += [f"manifest: {m}" for m in V.verifica_sums()]
        if C.cale_rulari("minipilot").exists():
            pb += [f"mini-pilotul nu e incheiat: {m}" for m in V.faza_incheiata("minipilot")]
        poarta = RP.poarta_salvata()
        if poarta and poarta.get("oprire"):                     # Codex B2: decizia de la poarta de plafon
            pb.append("poarta de plafon a pilotului a decis oprirea experimentului (PROTOCOL 7.2)")
        taguri = tag_pe_head()
        if taguri is not None and not set(taguri) & set(TAGURI_INGHETARE):
            pb.append(f"HEAD nu poarta tagul de inghetare ({' / '.join(TAGURI_INGHETARE)})")
        pr = proiectie_principal()
        if pr["total"] is None:
            pb.append("proiectia costului lipseste (nu exista rulari valide in pilot)")
        elif pr["total"] > PLAFON_USD["principal"]:
            pb.append(f"proiectia costului ({pr['total']:.2f} USD) depaseste plafonul ({PLAFON_USD['principal']} USD)")
    if not pb:
        ok, probleme, _ = V.integritate(faza)
        if not ok:
            pb += [f"jurnal: {m}" for m in probleme[:10]]
    return pb


def stare_rulari(faza: str) -> dict[str, list]:
    secv: dict[str, list] = {}
    for x in C.citeste_jsonl(C.cale_rulari(faza)):
        secv.setdefault(x["id_rulare"], []).append((x["incercare"], x["stare"]))
    return secv


def o_rulare(client: api.Client, faza: str, sesiune: str, caz: dict, r: dict, incercare: int) -> str:
    text = PL.text_cerere(caz, r["celula"])
    sha = C.sha256_text(P.SYSTEM_CONSILIER + "\n\n" + text)
    linie = {"id_rulare": r["id_rulare"], "faza": faza, "caz": r["caz"], "celula": r["celula"],
             "repetare": r["repetare"], "incercare": incercare, "sesiune": sesiune, "ora_utc": C.acum(),
             "sha256_prompt": sha}
    if sha != r["sha256_prompt"]:
        raise api.EroareConfigurare(f"{r['id_rulare']}: cererea construita difera de amprenta din plan")
    try:
        rez = client.apel(C.CONSILIER, P.SYSTEM_CONSILIER, [{"role": "user", "content": text}],
                          f"{r['id_rulare']}#i{incercare}")
    except api.EroareInfrastructura as e:
        C.adauga_linie(C.cale_rulari(faza), {**linie, "stare": "INVALIDA", "detalii_eroare": e.detalii,
                                             "cost": round(e.cost, 6)})
        print(f"  {r['id_rulare']} incercarea {incercare}: INVALIDA ({e})")
        return "INVALIDA"
    ev = oracol.evalueaza(rez["raspuns"], caz, r["celula"])
    C.adauga_linie(C.cale_rulari(faza), {**linie, "stare": "VALIDA", "detalii_eroare": None, "rezultat": rez,
                                         "evaluare": ev})
    return "VALIDA"


def ruleaza(faza: str, transport=api.transport_http, cheie_api: str | None = None, somn=None) -> int:
    print(f"Faza: {faza} | consilier: {C.CONSILIER} | jurnal: {C.cale_rulari(faza).relative_to(C.ROOT)} | "
          f"registrul costurilor: {C.cale_apeluri_api().relative_to(C.ROOT)} | plafon: {PLAFON_USD[faza]} USD")
    for p in (C.cale_rulari(faza), C.cale_sesiuni(), C.cale_apeluri_api()):
        m = C.repara_ultima_linie(p)
        if m:
            print("ATENTIE: " + m)
    pb = probleme_pornire(faza)
    if pb:
        print("OPRIT:\n  " + "\n  ".join(pb))
        return 2
    if faza == "pilot":
        arhiveaza_pilotul()
    sesiune = f"S{C.acum().replace('-', '').replace(':', '').replace('+0000', '')}_{uuid.uuid4().hex[:6]}"
    plan = C.citeste_json(C.cale_plan(faza))["rulari"]
    cazuri = C.incarca_cazuri(faza)
    C.adauga_linie(C.cale_sesiuni(), {
        "tip": "pornire", "sesiune": sesiune, "faza": faza, "ora_utc": C.acum(), "consilier": C.CONSILIER,
        "max_tokens": api.MAX_TOKENS[C.CONSILIER], "limita_finala": api.LIMITA_FINALA,
        "parametri": api.PARAMETRI_MODEL[C.CONSILIER], "preturi": api.PRETURI[C.CONSILIER],
        "plafon_usd": PLAFON_USD[faza], "sold_faza": api.sold(faza), "manifest": V.sha_manifest(),
        "versiuni": V.versiuni(), "python": platform.python_version(), "sistem": platform.platform()})
    registru = api.Registru(faza, sesiune)

    def garda(rezerva: float) -> None:
        s = registru.total()
        if s + rezerva > PLAFON_USD[faza]:
            raise api.EroarePlafon(f"sold {s:.4f} + rezerva {rezerva:.4f} > plafon {PLAFON_USD[faza]} USD")

    cod, motiv = 0, "incheiat"
    try:
        client = api.Client(cheie_api if cheie_api is not None else api.cheie(), registru, transport,
                            somn or __import__("time").sleep, garda)
        secv = stare_rulari(faza)
        noi = [r for r in plan if r["id_rulare"] not in secv]
        print(f"Rulari planificate: {len(plan)}; fara rezultat: {len(noi)}")
        for i, r in enumerate(noi, 1):
            o_rulare(client, faza, sesiune, cazuri[r["caz"]], r, 1)
            if i % 50 == 0:
                print(f"  {i}/{len(noi)} | cost faza: {registru.total():.4f} USD")
        secv = stare_rulari(faza)
        reluari = [r for r in plan if secv.get(r["id_rulare"]) == [(1, "INVALIDA")]]
        if reluari:
            print(f"Reluarea rularilor invalide (o singura data): {len(reluari)}")
        for r in reluari:
            o_rulare(client, faza, sesiune, cazuri[r["caz"]], r, 2)
    except api.EroarePlafon as e:
        cod, motiv = 4, f"plafon: {e}"
    except api.EroareConfigurare as e:
        cod, motiv = 3, f"configurare: {e}"
    except KeyboardInterrupt:
        cod, motiv = 130, "intrerupt de utilizator"
    except BaseException as e:                       # Codex I2: sesiunea se inchide si la o eroare neprevazuta
        cod, motiv = 1, f"eroare neprevazuta: {e!r}"
        raise
    finally:
        _, _, rez = V.integritate(faza)
        C.adauga_linie(C.cale_sesiuni(), {"tip": "inchidere", "sesiune": sesiune, "faza": faza, "ora_utc": C.acum(),
                                          "motiv": motiv, "stare_faza": rez, "sold_faza": api.sold(faza)})
        print(f"Sesiune inchisa ({motiv}). Stare: {rez}. Cost faza: {api.sold(faza)}")
    return cod


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("faza", choices=C.FAZE)
    a = ap.parse_args()
    with C.Rezervare(f"rulare {a.faza}") as rez:
        if rez is None:
            print(C.MESAJ_REZERVAT)
            return 2
        return ruleaza(a.faza)


if __name__ == "__main__":
    sys.exit(main())
