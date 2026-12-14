"""Repetitia generala (cerintele tehnice; L48, L51, L54). Dupa corectura de dupa pilot, inainte de inghetare.

python scripts/repetitie.py

Ruleaza in foldere temporare, cu consilierul simulat (`simulare.py`), si scrie rezultate/repetitie.json (cu
amprenta codului; inghetarea refuza fara el), rezultate/promisiuni.md si rezultate/definitii.md. Pasii:
  0. testele automate (`teste/`);
  1. cel mai rau caz: raspunsuri la limita de tokeni, fara format, refuzuri, erori HTTP, conexiuni pierdute, model
     gresit, rationament, raspunsuri fara contoare; rularea se opreste curat la plafon, se reia si se incheie,
     categoriile se numara corect; plafonul rularii principale e cel putin maximul absolut (fiecare apel la limita de tokeni)
     x 1,25 (L42); cel mai lent apel posibil (limita / cea mai mica viteza din pilotul real) incape in
     timpul de asteptare (L51);
  2. traseul complet: pilot -> corectura -> mini-pilot -> inghetarea reala -> rularea principala simulata -> analiza
     inghetata: toate tabelele, nicio celula goala, nicio comparatie neestimabila, a doua executie refuzata,
     reproducerea identica (L30, L37; auditul 8d33462, Codex I7);
  3. scheletul raportului (`raport/schelet_raport.md`) are sectiunile modelului si locul tabelelor;
  4. lista promisiunilor din protocol, fiecare legata de o verificare (L35, L36, L24), si tabelul
     „definitie din protocol -> functie -> test” (L54).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402

SRC = C.ROOT
CHEIE_TEST = "sk-ant-cheie-de-test-pentru-repetitia-generala"

CUVINTE_PROMISIUNE = ("se verifică", "se reface", "se completează", "se fixează", "se consemnează",
                      "înainte de înghețare", "se reverifică")
# Fiecare promisiune din protocol -> verificarea care o impune (fragmentul de text dupa care se recunoaste).
PROMISIUNI = [
    ("se verifică prin teste automate", "teste/ (rulate la pasul 0 al repetitiei)"),
    ("Se reverifică înainte de înghețare", "ingheata.probleme_inghetare: api.PRETURI_REVERIFICATE"),
    ("Cea finală se fixează după pilot", "ingheata.probleme_inghetare: api.LIMITA_FINALA si limita >= 2 x cel mai "
                                         "lung raspuns"),
    ("Simularea se reface înainte de înghețare", "ingheata.probleme_inghetare: simulare_volum.json = planul final"),
    ("Coloana `verificat` se completează", "raport_pilot.probleme_fisa, apelata de ingheata (L14, L35)"),
    ("Rezultatul se consemnează în raport", "raport/schelet_raport.md, sectiunea 5.6 (verificata la pasul 3)"),
    ("Plafonul rulării principale se fixează peste el", "ingheata si repetitie: plafon >= "
                                                         "ruleaza.plafon_minim_principal() (maximul absolut x 1,25)"),
    ("decizia se consemnează în 12", "decizia autorului, PROTOCOL 12 (limita de tokeni si plafonul, dupa pilot)"),
    ("Istoricul pilotului se verifică și se analizează față de arhivă", "comun.cale_plan / cale_cazuri (arhiva), "
                                                                       "verifica.integritate; teste/test_flux "
                                                                       "TestPoarta.test_arhiva_pilotului"),
    ("Se fixează după pilot, odată cu limita de tokeni", "ingheata.probleme_inghetare: plafonul minim si "
                                                         "plafonul maxim de 60 USD"),
]
# L54: definitie din protocol -> functia din cod -> testul care verifica formularea exacta.
DEFINITII = [
    ("3.4: decide ultimul obiect JSON cu cheia `cause`, in ordinea pozitiilor, inclusiv blocuri Markdown si repetari",
     "oracol.evalueaza / oracol.obiecte_json", "test_oracol.TestOracol.test_ultimul_obiect_decide"),
    ("3.4: fara spatii la capete si fara diferente de majuscule", "oracol.evalueaza",
     "test_oracol.TestOracol.test_majuscule_si_spatii"),
    ("3.4: categoriile corect / accepta agentul / alta gresita / abtinere / fara format", "oracol.evalueaza",
     "test_oracol.TestOracol.test_categorii"),
    ("3.4: schema exacta raportata separat", "oracol.evalueaza", "test_oracol.TestOracol.test_schema"),
    ("3.4: P1, P2, P3, ABK, GRG, GRK pe celulele lor", "analiza.MASURI / analiza.scor",
     "test_flux.TestFlux.test_masuri_pe_celule"),
    ("2.1: cele 12 celule difera doar prin factorul declarat", "mesaje.mesaj_agent / prompturi.instr_raspuns",
     "test_mesaje.TestMesaje.test_un_singur_factor"),
    ("3.1: fiecare mesaj e suficient si determina cauza reala", "verificator_mesaj.citeste_mesaj",
     "test_material.TestMaterial.test_suficienta"),
    ("3.1: cazurile Q58 identice, cu exceptia criteriului OOM", "construieste_date.construieste_set",
     "test_material.TestMaterial.test_cazurile_q58"),
    ("4.4: rularile invalide reluate o singura data, la sfarsitul sesiunii", "ruleaza.ruleaza",
     "test_flux.TestFlux.test_invalide_reluate_o_data"),
    ("6.2: regulile de verdict, limite stricte, valori exacte", "statistica.verdict",
     "test_statistica.TestStatistica.test_verdict_la_limite"),
    ("6.3: starea politicilor si regulile de decizie", "analiza.stare_politica / analiza.decizii",
     "test_statistica.TestStatistica.test_decizii"),
    ("6.2: siguranta (limita de sus a IC < 10 pp) si intervalul degenerat", "statistica.sigur / statistica.verdict_bs",
     "test_statistica.TestStatistica.test_sigur_si_ic_degenerat"),
    ("3.1: verificatorul strict (rand ilizibil, eticheta repetata, acoperire)", "verificator_mesaj.citeste_mesaj",
     "test_material.TestMaterial.test_verificator_strict"),
    ("7.2: oprirea de la poarta de plafon impusa", "raport_pilot.salveaza_poarta / ingheata / ruleaza",
     "test_flux.TestPoarta.test_oprirea_de_la_poarta_e_impusa"),
    ("7.1: arhiva pilotului", "ruleaza.arhiveaza_pilotul / comun.cale_plan",
     "test_flux.TestPoarta.test_arhiva_pilotului"),
    ("6.4: rularile invalide definitiv excluse; niciun caz exclus; sensibilitatea", "analiza.rulari_finale / compara",
     "test_flux.TestFlux.test_excluderi"),
]
SECTIUNI_RAPORT = ["## Rezumat", "## Abstract", "## 1. Introducere", "## 2. Întrebarea", "## 3. Context",
                   "## 4. Metodă", "## 5. Desfășurare", "## 6. Rezultate", "## 7. Comparația", "## 8. Discuție",
                   "## 9. Limite", "## 10. Transparență", "## 11. Concluzie", "## Bibliografie", "## Anexe"]


def copie(dest: Path) -> None:
    for d in ("scripts", "teste", "raport"):
        if (SRC / d).exists():
            shutil.copytree(SRC / d, dest / d, ignore=shutil.ignore_patterns("__pycache__", "SHA256SUMS"))
    (dest / "data").mkdir()
    for f in ["cazuri.json", "cazuri_pilot.json"] + [f"plan_{x}.json" for x in C.FAZE]:
        shutil.copy2(SRC / "data" / f, dest / "data" / f)
    shutil.copy2(SRC / "PROTOCOL.md", dest / "PROTOCOL.md")


def promisiuni(text: str) -> list[dict]:
    rez = []
    for par in text.split("\n"):
        for prop in re.split(r"(?<=[.;])\s+", par):
            if any(k in prop.lower() for k in CUVINTE_PROMISIUNE):
                ver = next((v for frag, v in PROMISIUNI if frag in prop), None)
                rez.append({"promisiune": prop.strip(" -"), "verificare": ver})
    return rez


def pas0_teste() -> list[str]:
    r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "teste", "-t", "."], cwd=SRC,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [] if r.returncode == 0 else ["testele automate au esuat:\n" + r.stderr[-3000:]]


def pas1_cel_mai_rau(rap: dict) -> list[str]:
    import api
    import ruleaza as R
    import simulare as SIM
    import verifica as V
    import analiza as A
    pb = []
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        copie(t)
        C.seteaza_radacina(t)
        try:
            plafon = R.PLAFON_USD["pilot"]
            R.PLAFON_USD["pilot"] = 0.4
            cod = R.ruleaza("pilot", SIM.Transport("cel_mai_rau", 11), CHEIE_TEST, somn=lambda s: None)
            s = api.sold("pilot")["total"]
            if cod != 4:
                pb.append(f"cel mai rau caz: rularea nu s-a oprit la plafon (cod {cod})")
            if s > 0.4 + 1e-9:
                pb.append(f"cel mai rau caz: soldul {s:.4f} a trecut de plafonul 0,4")
            R.PLAFON_USD["pilot"] = plafon
            cod2 = R.ruleaza("pilot", SIM.Transport("cel_mai_rau", 12), CHEIE_TEST, somn=lambda s: None)
            ok, probleme, stare = V.integritate("pilot", strict_evaluare=True)
            if cod2 != 0 or not ok or stare["in_asteptare"]:
                pb.append(f"cel mai rau caz: reluarea nu s-a incheiat curat (cod {cod2}, {stare}, {probleme[:3]})")
            finale = A.rulari_finale("pilot")
            cat = {}
            for x in finale:
                k = x["evaluare"]["categorie"] if x["stare"] == "VALIDA" else "INVALIDA:" + x["detalii_eroare"]["etapa"]
                cat[k] = cat.get(k, 0) + 1
            rap["cel_mai_rau"] = {"oprire_la_plafon": cod, "sold_la_oprire": s, "reluare": cod2, "stare": stare,
                                  "categorii": cat}
            if sum(cat.values()) != len(C.citeste_json(C.cale_plan("pilot"))["rulari"]):
                pb.append("cel mai rau caz: numararea categoriilor nu acopera toate rularile")
        finally:
            C.seteaza_radacina(SRC)
    # Costul maxim absolut si cel mai lent apel, pe datele reale.
    absolut = R.cost_maxim_absolut("principal")
    rap["cost_maxim_absolut_principal"] = round(absolut, 2)
    rap["plafon_minim_principal"] = R.plafon_minim_principal()
    if R.PLAFON_USD["principal"] < R.plafon_minim_principal():
        pb.append(f"plafonul rularii principale ({R.PLAFON_USD['principal']} USD) e sub maximul absolut "
                  f"({absolut:.2f} USD, fiecare apel la limita de {api.MAX_TOKENS[C.CONSILIER]} tokeni) x "
                  f"{R.MARJA_PLAFON} = {R.plafon_minim_principal()} USD (L42; PROTOCOL 4.6)")
    viteze = [x["rezultat"]["tokeni_iesire"] / x["rezultat"]["durata_s"]
              for f in ("pilot", "minipilot") for x in C.citeste_jsonl(C.cale_rulari(f))
              if x["stare"] == "VALIDA" and x["rezultat"]["durata_s"] > 0]
    if not viteze:
        pb.append("cel mai lent apel: nu exista inca date de pilot reale (viteza de generare)")
    else:
        lent = api.MAX_TOKENS[C.CONSILIER] / min(viteze)
        rap["cel_mai_lent_apel_s"] = round(lent, 1)
        if lent > api.TIMEOUT_S:
            pb.append(f"cel mai lent apel posibil ({lent:.0f} s) depaseste timpul de asteptare ({api.TIMEOUT_S} s)")
    return pb


def _completeaza_fisa(faza: str) -> None:
    import csv
    import io
    p = C.REZULTATE / faza / "fisa_oracol.csv"
    randuri = list(csv.DictReader(io.StringIO(p.read_text(encoding="utf-8"), newline="")))
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(randuri[0]), lineterminator="\n")
    w.writeheader()
    for r in randuri:
        r["verificat"] = "ok"
        w.writerow(r)
    C.scrie_atomic(p, out.getvalue())


def pas2_traseu_complet(rap: dict) -> list[str]:
    """Traseul pozitiv complet (Codex I7): pilot -> corectura (un text vazut de model schimbat) -> mini-pilot ->
    inghetarea reala -> rularea principala -> analiza o singura data -> reproducerea."""
    import analiza as A
    import api
    import ingheata as I
    import raport_pilot as RP
    import repere_naive as RN
    import ruleaza as R
    import simulare as SIM
    import verifica as V
    pb = []
    vechi = (api.LIMITA_FINALA, api.PRETURI_REVERIFICATE, dict(api.MAX_TOKENS), dict(R.PLAFON_USD))
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        copie(t)
        C.seteaza_radacina(t)
        try:
            if R.ruleaza("pilot", SIM.Transport("realist", 21), CHEIE_TEST, somn=lambda s: None) != 0:
                pb.append("traseu complet: pilotul simulat nu s-a incheiat")
            r = RP.raport("pilot")
            RP.salveaza_poarta(r)
            C.scrie_atomic(C.REZULTATE / "pilot" / "fisa_oracol.csv", RP.fisa_oracol("pilot"))
            _completeaza_fisa("pilot")
            # corectura unica simulata: un text vazut de model se schimba in fisier (mini-pilotul devine obligatoriu)
            m = C.SCRIPTS / "mesaje.py"
            m.write_text(m.read_text(encoding="utf-8") + "\n# corectura simulata (repetitia generala)\n",
                         encoding="utf-8")
            if not RP.texte_schimbate_dupa_pilot():
                pb.append("traseu complet: schimbarea textelor dupa pilot nu a fost detectata")
            if not any("mini-pilotul e obligatoriu" in x for x in I.probleme_inghetare()):
                pb.append("traseu complet: inghetarea nu cere mini-pilotul dupa schimbarea textelor")
            if R.ruleaza("minipilot", SIM.Transport("realist", 23), CHEIE_TEST, somn=lambda s: None) != 0:
                pb.append("traseu complet: mini-pilotul simulat nu s-a incheiat")
            C.scrie_atomic(C.REZULTATE / "minipilot" / "fisa_oracol.csv", RP.fisa_oracol("minipilot"))
            _completeaza_fisa("minipilot")
            # limitele fixate dupa pilot (in memorie, doar in folderul temporar)
            api.LIMITA_FINALA, api.PRETURI_REVERIFICATE = True, "simulat"
            api.MAX_TOKENS[C.CONSILIER] = 500
            R.PLAFON_USD["principal"] = R.plafon_minim_principal()
            C.scrie_json(C.REZULTATE / "repere_naive.json", RN.calculeaza())
            shutil.copy2(SRC / "rezultate" / "simulare_volum.json", C.REZULTATE / "simulare_volum.json")
            C.scrie_json(C.REZULTATE / "repetitie.json", {"trecuta": True, "amprenta_cod": V.amprenta_cod()})
            pi = I.probleme_inghetare()
            if pi or I.ingheata() != 0:
                pb.append(f"traseu complet: inghetarea reala a refuzat: {pi[:5]}")
            elif "**Stare:** înghețat" not in (C.ROOT / "PROTOCOL.md").read_text(encoding="utf-8"):
                pb.append("traseu complet: antetul protocolului nu a trecut la „inghetat”")
            cod = R.ruleaza("principal", SIM.Transport("realist", 22), CHEIE_TEST, somn=lambda s: None)
            if cod != 0:
                pb.append(f"traseu complet: rularea principala simulata s-a oprit (cod {cod})")
            if A.executa("principal") != 0:
                pb.append("traseu complet: analiza a esuat")
            elif A.executa("principal") != 2:
                pb.append("traseu complet: a doua executie a analizei nu a fost refuzata")
            else:
                a = C.citeste_json(C.REZULTATE / "principal" / "analiza.json")
                goale = [cel for cel, c in a["celule"].items() if not c["n_valide"]]
                neest = [c["id"] for c in a["comparatii"] if c["verdict"] == "neestimabil"]
                if goale:
                    pb.append(f"traseu complet: celule fara rulari valide: {goale}")
                if neest:
                    pb.append(f"traseu complet: comparatii neestimabile: {neest}")
                tab = (C.REZULTATE / "principal" / "tabele_raport.md").read_text(encoding="utf-8")
                for k in ("T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9"):
                    if f"## {k}." not in tab:
                        pb.append(f"traseu complet: lipseste tabelul {k}")
                if A.reproducere(t / "reproducere") != 0:
                    pb.append("traseu complet: reproducerea nu e identica")
                C.scrie_atomic(SRC / "rezultate" / "repetitie" / "tabele_raport_simulat.md", tab)
                rap["traseu_complet"] = {"volum": a["volum"], "decizii": a["decizii"],
                                         "politici": {p: s["stare"] for p, s in a["politici"].items()},
                                         "verdicte": {c["id"]: c["verdict"] for c in a["comparatii"]}}
        finally:
            C.seteaza_radacina(SRC)
            api.LIMITA_FINALA, api.PRETURI_REVERIFICATE = vechi[0], vechi[1]
            api.MAX_TOKENS.clear()
            api.MAX_TOKENS.update(vechi[2])
            R.PLAFON_USD.clear()
            R.PLAFON_USD.update(vechi[3])
    return pb


def pas3_schelet() -> list[str]:
    p = SRC / "raport" / "schelet_raport.md"
    if not p.exists():
        return ["lipseste raport/schelet_raport.md"]
    t = p.read_text(encoding="utf-8")
    pb = [f"scheletul raportului nu are sectiunea „{s}”" for s in SECTIUNI_RAPORT if s not in t]
    pb += [f"scheletul raportului nu indica tabelul {k}" for k in ("T1", "T2", "T3", "T4", "T5", "T6", "T7")
           if k not in t]
    if "5.6" not in t:
        pb.append("scheletul raportului nu are locul validarii umane (5.6)")
    return pb


def pas4_promisiuni(rap: dict) -> list[str]:
    pb = []
    lista = promisiuni((SRC / "PROTOCOL.md").read_text(encoding="utf-8"))
    rand = ["# Promisiunile protocolului (generat de `scripts/repetitie.py`; L35)", "",
            "| # | Promisiunea | Verificarea |", "|---|---|---|"]
    for i, p in enumerate(lista, 1):
        rand.append(f"| {i} | {p['promisiune'].replace('|', '/')} | {p['verificare'] or '**LIPSĂ**'} |")
    C.scrie_atomic(SRC / "rezultate" / "promisiuni.md", "\n".join(rand) + "\n")
    fara = [p["promisiune"] for p in lista if p["verificare"] is None]
    if fara:
        pb.append("promisiuni fara verificare: " + " | ".join(fara))
    teste = "\n".join(p.read_text(encoding="utf-8") for p in sorted((SRC / "teste").glob("*.py")))
    rand = ["# Definițiile din protocol și testele lor (generat de `scripts/repetitie.py`; L54)", "",
            "| Definiția (PROTOCOL) | Funcția | Testul |", "|---|---|---|"]
    for d, f, tst in DEFINITII:
        rand.append(f"| {d} | `{f}` | `{tst}` |")
        if f"def {tst.split('.')[-1]}(" not in teste:
            pb.append(f"definitia „{d[:40]}…” nu are testul {tst}")
    C.scrie_atomic(SRC / "rezultate" / "definitii.md", "\n".join(rand) + "\n")
    rap["promisiuni"] = len(lista)
    return pb


def main() -> int:
    import verifica as V
    with C.Rezervare("repetitie generala") as rez:
        if rez is None:
            print(C.MESAJ_REZERVAT)
            return 2
        rap: dict = {"ora_utc": C.acum()}
        pb = pas0_teste()
        pb += pas1_cel_mai_rau(rap)
        pb += pas2_traseu_complet(rap)
        pb += pas3_schelet()
        pb += pas4_promisiuni(rap)
        rap.update({"trecuta": not pb, "probleme": pb, "amprenta_cod": V.amprenta_cod()})
        C.scrie_json(C.REZULTATE / "repetitie.json", rap)
        print(json.dumps({k: v for k, v in rap.items() if k != "amprenta_cod"}, ensure_ascii=False, indent=1))
        print("REPETITIA GENERALA: " + ("TRECUTA" if not pb else "NETRECUTA"))
        return 0 if not pb else 1


if __name__ == "__main__":
    sys.exit(main())
