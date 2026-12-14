"""Inghetarea (PROTOCOL 8). Se ruleaza o singura data, din clona repo-ului (L28), dupa corectura unica, mini-pilot
(daca a fost nevoie) si repetitia generala.

python scripts/ingheata.py

Refuza daca: SHA256SUMS exista deja; lipsesc fisiere; cazurile, planurile sau reperele naive nu corespund
generatoarelor; repetitia generala nu a trecut pe codul curent (L48); pilotul nu e incheiat sau fisa oracolului lui
nu e verificata de mana (L14, L35); mini-pilotul lipseste desi textele vazute de model s-au schimbat dupa pilot ori
pilotul a dat un semnal de validitate, sau mini-pilotul are semnale ramase; limita de tokeni nu e marcata finala
sau e sub dublul celui mai lung raspuns (L22); preturile nu au fost reverificate; proiectia costului depaseste
plafonul, plafonul e sub maximul absolut x 1,25 sau trece de 60 USD (L42, L47); simularea volumului nu corespunde planului final (L36). Apoi trece
antetul protocolului la „inghetat” (L24) si scrie manifestul.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import api  # noqa: E402
import comun as C  # noqa: E402
import construieste_date as G  # noqa: E402
import plan as PL  # noqa: E402
import raport_pilot as RP  # noqa: E402
import repere_naive as RN  # noqa: E402
import ruleaza as R  # noqa: E402
import simulare_volum as SV  # noqa: E402
import verifica as V  # noqa: E402

TAG = "v1.0-inghetat"
STARE_INGHETAT = f"**Stare:** înghețat, tag `{TAG}` (manifestul în `scripts/SHA256SUMS`)."
_RAND_STARE = re.compile(r"^\*\*Stare:\*\*.*$", re.MULTILINE)


def probleme_inghetare() -> list[str]:
    if C.SUMS.exists():
        return ["SHA256SUMS exista deja; inghetarea se face o singura data"]
    lipsa = [p.name for p in V.fisiere_inghetate() if not p.exists()]
    if lipsa:
        return ["lipsesc fisiere: " + ", ".join(lipsa)]
    pb = []
    for set_, cale in (("principal", C.DATA / "cazuri.json"), ("pilot", C.DATA / "cazuri_pilot.json")):
        if C.citeste_json(cale) != G.construieste_set(set_):
            pb.append(f"{cale.name} nu corespunde generatorului")
    for f in C.FAZE:
        if C.citeste_json(C.cale_plan(f, generator=True)) != PL.construieste_plan(f):
            pb.append(f"{C.cale_plan(f, generator=True).name} nu corespunde generatorului")
    rn = C.REZULTATE / "repere_naive.json"
    if not rn.exists() or C.citeste_json(rn) != RN.calculeaza():
        pb.append("rezultate/repere_naive.json lipseste sau e vechi: ruleaza scripts/repere_naive.py")
    rep = C.REZULTATE / "repetitie.json"
    if not rep.exists():
        pb.append("lipseste rezultate/repetitie.json: ruleaza scripts/repetitie.py (L48)")
    else:
        r = C.citeste_json(rep)
        if not r.get("trecuta"):
            pb.append("repetitia generala nu a trecut")
        elif r.get("amprenta_cod") != V.amprenta_cod():
            pb.append("repetitia generala a trecut pe alt cod decat cel curent: ruleaz-o din nou")
    # Pilotul, fisa oracolului si mini-pilotul.
    pb += [f"pilot: {m}" for m in V.faza_incheiata("pilot")]
    faze = ["pilot"]
    if not V.faza_incheiata("pilot"):
        pb += [f"pilot: {m}" for m in RP.probleme_fisa("pilot")]
        schimbate = RP.texte_schimbate_dupa_pilot()
        poarta = RP.poarta_salvata()
        if poarta is None:
            pb.append("decizia portilor pilotului nu e salvata (python scripts/raport_pilot.py pilot)")
            poarta = {}
        elif poarta.get("oprire"):
            pb.append("poarta de plafon a decis oprirea experimentului (PROTOCOL 7.2): nu se ingheata")
        elif poarta.get("decizie_plafon") == "nedeterminata":
            pb.append("poarta de plafon e nedeterminata (date lipsa in ASGN): decizia autorului in PROTOCOL 12, apoi "
                      "actualizeaza rezultate/pilot/poarta.json")
        semnale = poarta.get("semnale_validitate_initiale", [])
        minipilot = C.cale_rulari("minipilot").exists()
        if (schimbate or semnale) and not minipilot:
            pb.append("mini-pilotul e obligatoriu (" + "; ".join(
                (["texte schimbate: " + ", ".join(schimbate)] if schimbate else []) + semnale) + ")")
        if minipilot:
            faze.append("minipilot")
            pb += [f"mini-pilot: {m}" for m in V.faza_incheiata("minipilot")]
            if not V.faza_incheiata("minipilot"):
                pb += [f"mini-pilot: semnal ramas: {m}" for m in RP.raport("minipilot")["porti"]["validitate"]]
                pb += [f"mini-pilot: {m}" for m in RP.probleme_fisa("minipilot")]
    # Limita de tokeni (L22), preturile, costul (L42, L47).
    if not api.LIMITA_FINALA:
        pb.append("api.LIMITA_FINALA este False: fixeaza limita de tokeni dupa pilot")
    for f in faze:
        valide = [x for x in C.citeste_jsonl(C.cale_rulari(f)) if x["stare"] == "VALIDA"]
        if valide:
            t = max(x["rezultat"]["tokeni_iesire"] for x in valide)
            if api.MAX_TOKENS[C.CONSILIER] < 2 * t:
                pb.append(f"limita de tokeni {api.MAX_TOKENS[C.CONSILIER]} < 2 x {t} (cel mai lung raspuns, faza {f})")
    for f in faze:                                                       # L60
        cpt = RP.caractere_pe_token(f)
        if cpt is not None and cpt < 2:
            pb.append(f"raportul minim caractere/token in faza {f} e {cpt} < 2: rezerva din api.rezerva_apel nu e "
                      "acoperitoare (L60)")
    if not api.PRETURI_REVERIFICATE:
        pb.append("api.PRETURI_REVERIFICATE lipseste: reverifica preturile Sonnet 5.5 si treci data")
    if R.PLAFON_USD["principal"] > R.PLAFON_MAXIM_USD:
        pb.append(f"plafonul rularii principale depaseste {R.PLAFON_MAXIM_USD} USD (L47)")
    minim = R.plafon_minim_principal()
    if R.PLAFON_USD["principal"] < minim:
        pb.append(f"plafonul rularii principale ({R.PLAFON_USD['principal']} USD) e sub maximul absolut x "
                  f"{R.MARJA_PLAFON} = {minim} USD (limita de {api.MAX_TOKENS[C.CONSILIER]} tokeni): scrie "
                  f"{minim} in ruleaza.PLAFON_USD sau coboara limita; peste {R.PLAFON_MAXIM_USD} USD, decizia autorului")
    pr = R.proiectie_principal()
    if pr["total"] is None or pr["total"] > R.PLAFON_USD["principal"]:
        pb.append(f"proiectia costului ({pr['total']}) lipseste sau depaseste plafonul ({R.PLAFON_USD['principal']})")
    sim = C.REZULTATE / "simulare_volum.json"
    n = len(C.citeste_json(C.DATA / "cazuri.json")["cazuri"])
    if not sim.exists():
        pb.append("lipseste rezultate/simulare_volum.json")
    else:
        p = C.citeste_json(sim).get("plan") or {}
        if (p != SV.plan_simulare(n, p.get("seturi", 0), p.get("b", 0), p.get("seturi_decizii", 0),
                                  p.get("b_decizii", 0))
                or p.get("seturi", 0) < 200 or p.get("b", 0) < 1000 or p.get("seturi_decizii", 0) < 100):
            pb.append("simularea volumului nu corespunde planului final: ruleaza scripts/simulare_volum.py")
    return pb


def actualizeaza_antet() -> bool:
    p = C.ROOT / "PROTOCOL.md"
    text = p.read_text(encoding="utf-8")
    if len(_RAND_STARE.findall(text)) != 1:
        return False
    C.scrie_atomic(p, _RAND_STARE.sub(lambda _: STARE_INGHETAT, text, count=1))
    return True


def ingheata() -> int:
    pb = probleme_inghetare()
    if pb:
        print("OPRIT:\n  " + "\n  ".join(pb))
        return 2
    if not actualizeaza_antet():
        print("OPRIT: PROTOCOL.md trebuie sa aiba exact un rand „**Stare:**”.")
        return 2
    C.scrie_atomic(C.SUMS, V.text_manifest())
    print(f"Antetul protocolului: {STARE_INGHETAT}")
    print(f"Scris {C.SUMS.relative_to(C.ROOT)}; SHA-256 al manifestului: {V.sha_manifest()}")
    print(f"Urmeaza: commit, apoi tagul Git {TAG}, inainte de prima rulare principala.")
    return 0


def main() -> int:
    with C.Rezervare("inghetare") as rez:
        if rez is None:
            print(C.MESAJ_REZERVAT)
            return 2
        return ingheata()


if __name__ == "__main__":
    sys.exit(main())
