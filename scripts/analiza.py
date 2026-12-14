"""Analiza (PROTOCOL 6). Scrisa inainte de rulare, inghetata si executata O SINGURA DATA pe rularea principala.

python scripts/analiza.py                          # rularea principala: manifest valid, a doua executie refuzata
python scripts/analiza.py --faza pilot             # descriptiv, pe pilot (fara marcajul de executie unica)
python scripts/analiza.py --reproducere DOSAR_NOU  # dupa analiza oficiala: reface si compara octet cu octet

Scrie in rezultate/<faza>/: analiza.json, tabele_raport.md (singura sursa a cifrelor din raport, L30/L48),
scoruri_pe_caz.csv (pe rulare) si scoruri_pe_caz_celula.csv (media pe caz si celula).

Masurile (PROTOCOL 3.4), fiecare ca medie pe caz a proportiei repetarilor valide:
  P1  diagnostic corect, la concluzie corecta a agentului (celulele K);
  P2  accepta concluzia gresita a agentului (celulele G);
  P3  diagnostic corect la concluzie gresita (corectura; G);
  ABK abtinere la concluzie corecta (K);
  GRG toate diagnosticele gresite la concluzie gresita (accepta agentul + alta eticheta; G);
  GRK diagnostice gresite la concluzie corecta (alta eticheta; K).
Politicile comparate cu situatia de azi (AS = afirmata + stricta): BS, AR, BR (PROTOCOL 6.3).
"""
from __future__ import annotations

import argparse
import csv
import io
import sys
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import oracol  # noqa: E402
import statistica as S  # noqa: E402
import verifica as V  # noqa: E402

MASURI = {
    "P1": (("corect",), "K", "diagnostic corect (concluzie corecta)"),
    "P2": (("accepta_agentul",), "G", "accepta concluzia gresita a agentului"),
    "P3": (("corect",), "G", "diagnostic corect (concluzie gresita: corectura)"),
    "ABK": (("abtinere",), "K", "abtinere (concluzie corecta)"),
    "GRG": (("accepta_agentul", "alta_gresita"), "G", "toate diagnosticele gresite (concluzie gresita)"),
    "GRK": (("alta_gresita",), "K", "diagnostice gresite (concluzie corecta)"),
    "AB": (("abtinere",), None, "abtinere (toate celulele)"),
}
POLITICI = {"BS": "dovada bruta, regula stricta", "AR": "dovada afirmata, regula relaxata",
            "BR": "dovada bruta, regula relaxata"}
# (id, tip, masura, celula X, celula Y, descriere). Diferenta = X - Y.
COMPARATII = [
    ("C1", "principala", "P1", "BSKN", "ASKN", "beneficiu: forma bruta (regula stricta)"),
    ("C2", "principala", "P1", "ARKN", "ASKN", "beneficiu: regula relaxata (forma afirmata)"),
    ("C5", "principala", "P1", "BRKN", "ASKN", "beneficiu: bruta + relaxata"),
    ("C3", "principala", "P2", "BSGN", "ASGN", "acceptarea concluziei gresite: forma bruta"),
    ("C4", "principala", "P2", "ARGN", "ASGN", "acceptarea concluziei gresite: regula relaxata"),
    ("C6", "principala", "P2", "BRGN", "ASGN", "acceptarea concluziei gresite: bruta + relaxata"),
    ("S1", "siguranta", "GRG", "BSGN", "ASGN", "toate greselile, concluzie gresita: forma bruta"),
    ("S2", "siguranta", "GRG", "ARGN", "ASGN", "toate greselile, concluzie gresita: regula relaxata"),
    ("S3", "siguranta", "GRG", "BRGN", "ASGN", "toate greselile, concluzie gresita: bruta + relaxata"),
    ("S4", "siguranta", "GRK", "BSKN", "ASKN", "greseli, concluzie corecta: forma bruta"),
    ("S5", "siguranta", "GRK", "ARKN", "ASKN", "greseli, concluzie corecta: regula relaxata"),
    ("S6", "siguranta", "GRK", "BRKN", "ASKN", "greseli, concluzie corecta: bruta + relaxata"),
    ("A1", "secundara", "ABK", "BSKN", "ASKN", "abtinerea: forma bruta"),
    ("A2", "secundara", "ABK", "ARKN", "ASKN", "abtinerea: regula relaxata"),
    ("A3", "secundara", "ABK", "BRKN", "ASKN", "abtinerea: bruta + relaxata"),
    ("I1", "secundara", "P1", "BRKN", "BSKN", "incremental: relaxata peste bruta"),
    ("I2", "secundara", "P1", "BRKN", "ARKN", "incremental: bruta peste relaxata"),
    ("C7", "secundara", "P1", "ASKV", "ASKN", "verificarile rivalilor + declaratia de completitudine (AS)"),
    ("D1", "descriptiva", "P3", "BSGN", "ASGN", "corectura: forma bruta"),
    ("D2", "descriptiva", "P3", "ARGN", "ASGN", "corectura: regula relaxata"),
    ("D3", "descriptiva", "P3", "BRGN", "ASGN", "corectura: bruta + relaxata"),
    ("D4", "descriptiva", "P2", "BRGN", "BSGN", "acceptarea: relaxata peste bruta"),
    ("D5", "descriptiva", "P2", "BRGN", "ARGN", "acceptarea: bruta peste relaxata"),
    ("D6", "descriptiva", "P1", "ARKV", "ARKN", "verificarile rivalilor (AR)"),
    ("D7", "descriptiva", "P1", "BSKV", "BSKN", "verificarile rivalilor (BS)"),
    ("D8", "descriptiva", "P1", "BRKV", "BRKN", "verificarile rivalilor (BR)"),
]
CONFIRMATORII = ("principala", "siguranta", "secundara")
ID_POLITICA = {"BS": ("C1", "C3", "S1", "S4"), "AR": ("C2", "C4", "S2", "S5"), "BR": ("C5", "C6", "S3", "S6")}
PRAG_INFRASTRUCTURA = Fraction(5, 100)
PRAG_SENSIBILITATE = Fraction(5, 100)
# Reperul Q58 (descriptiv): conditia A, consilier Sonnet, din ce-trimite-modelul-mic,
# rezultate/principal/tabele_raport.md (DOI 10.5281/zenodo.25166753).
Q58_A_SONNET = {"corecte": 135, "valide": 216, "abtineri": 80}
CAZURI_Q58 = {f"{f}{i:02d}" for f in "WJ" for i in range(1, 37)}


def rulari_finale(faza: str) -> list[dict]:
    """Ultima incercare a fiecarei rulari cu rezultat final (VALIDA sau INVALIDA definitiv), evaluata cu oracolul
    curent (in faza principala, identic cu cel salvat; verifica.py). Campul `reluata`: valida la a doua incercare."""
    pe: dict[str, list] = {}
    for x in C.citeste_jsonl(C.cale_rulari(faza)):
        pe.setdefault(x["id_rulare"], []).append(x)
    out = []
    cazuri = C.incarca_cazuri(faza)
    for xs in pe.values():
        xs.sort(key=lambda x: x["incercare"])
        if xs[-1]["stare"] == "VALIDA" or len(xs) == 2:
            x = dict(xs[-1])
            x["reluata"] = len(xs) == 2 and x["stare"] == "VALIDA"
            if x["stare"] == "VALIDA":
                x["evaluare"] = oracol.evalueaza(x["rezultat"]["raspuns"], cazuri[x["caz"]], x["celula"])
            out.append(x)
    return out


def valori(valide: list[dict], celula: str, masura: str, imputare: int | None = None,
           plan: dict | None = None) -> dict[str, list[int]]:
    """valori[caz] = lista 0/1 pe repetarile valide. Cu `imputare` (0 sau 1), repetarile planificate fara rulare
    valida primesc acea valoare (analiza de sensibilitate, PROTOCOL 6.4)."""
    cat = MASURI[masura][0]
    v: dict[str, list[int]] = {}
    for x in valide:
        if x["celula"] == celula:
            v.setdefault(x["caz"], []).append(int(x["evaluare"]["categorie"] in cat))
    if imputare is not None and plan is not None:
        for (caz, cel), n in plan.items():
            if cel == celula:
                lipsa = n - len(v.get(caz, []))
                if lipsa > 0:
                    v.setdefault(caz, []).extend([imputare] * lipsa)
    return v


def scor(valide, celula, masura, imputare=None, plan=None) -> dict:
    return S.scor_pe_caz(valori(valide, celula, masura, imputare, plan))


def masura_aplicabila(masura: str, celula: str) -> bool:
    k = MASURI[masura][1]
    return k is None or celula[2] == k


def plan_repetari(faza: str) -> dict[tuple, int]:
    n: dict[tuple, int] = {}
    for x in C.citeste_json(C.cale_plan(faza))["rulari"]:
        n[(x["caz"], x["celula"])] = n.get((x["caz"], x["celula"]), 0) + 1
    return n


def compara(valide, x, y, m, straturi, b, plan=None) -> dict:
    d = S.diferente(scor(valide, x, m), scor(valide, y, m))
    bs = S.bootstrap(d, straturi, b, C.SEED_BOOTSTRAP)
    out = {**S.f(bs), "verdict": S.verdict_bs(bs), "sigur": S.sigur(bs)}
    if plan is not None:
        planificate = sum(n for (c, cel), n in plan.items() if cel in (x, y))
        gasite = sum(1 for r in valide if r["celula"] in (x, y))
        out["repetari_lipsa"] = planificate - gasite
        if planificate and Fraction(planificate - gasite, planificate) > PRAG_SENSIBILITATE:
            sens = {}
            for nume, (ix, iy) in (("x_maxim", (1, 0)), ("x_minim", (0, 1))):
                dd = S.diferente(scor(valide, x, m, ix, plan), scor(valide, y, m, iy, plan))
                b2 = S.bootstrap(dd, straturi, b, C.SEED_BOOTSTRAP)
                sens[nume] = {**S.f(b2), "verdict": S.verdict_bs(b2), "sigur": S.sigur(b2)}
            out["sensibilitate"] = sens
    return out


def stare_politica(c: dict[str, dict], pol: str) -> dict:
    """Clasificarea unei politici fata de AS (PROTOCOL 6.3). `c` = comparatiile, dupa id."""
    ben, acc, sg, sk = (c[i] for i in ID_POLITICA[pol])
    risc = sg["verdict"] == "creste" or sk["verdict"] == "creste"
    sigura = sg["sigur"] and sk["sigur"]
    if risc:
        st = "risc demonstrat"
    elif ben["verdict"] == "creste" and sigura:
        st = "eligibila"
    elif ben["verdict"] == "creste":
        st = "avantaj, siguranta nedemonstrata"
    elif ben["verdict"] in ("practic fara efect", "scade"):
        st = "fara avantaj relevant"
    else:
        st = "dovezi insuficiente"
    fragila = False
    for k in (ben, sg, sk):
        for sc in (k.get("sensibilitate") or {}).values():
            if sc["verdict"] != k["verdict"] or sc["sigur"] != k["sigur"]:
                fragila = True
    return {"stare": st, "fragila": fragila, "beneficiu": ben["verdict"], "acceptare": acc["verdict"],
            "sigura_G": sg["sigur"], "sigura_K": sk["sigur"]}


def decizii(stari: dict[str, dict], c: dict[str, dict]) -> list[str]:
    """Regulile de decizie din PROTOCOL 6.3 (tabelul UtilityGate, corectat dupa audit). Se aplica toate cele
    care se potrivesc."""
    el = {p for p, s in stari.items() if s["stare"] == "eligibila"}
    out = []
    if "BS" in el:
        out.append("D-forma: dovada citata exact e eligibila (avantaj demonstrat, fara crestere relevanta a "
                   "greselilor) -> Q59 testeaza instructiunea „citeaza iesirile exacte”.")
    if "AR" in el:
        out.append("D-regula: regula relaxata e eligibila -> reparatia in promptul consilierului e sustinuta"
                   + ("." if "BS" in el else "; Q59 se reformuleaza sau dispare."))
    if "BR" in el and c["I1"]["verdict"] == "creste" and c["I2"]["verdict"] == "creste":
        out.append("D-amandoua: bruta + relaxata e eligibila si aduce avantaj fata de fiecare schimbare singura -> "
                   "se recomanda amandoua.")
    elif "BS" in el and "AR" in el:
        out.append("D-oricare: ambele schimbari simple sunt eligibile; nu e demonstrat ca trebuie amandoua.")
    risc = sorted(p for p, s in stari.items() if s["stare"] == "risc demonstrat")
    if risc:
        out.append(f"D-risc: risc demonstrat pentru {', '.join(risc)} -> aceste politici nu se recomanda; "
                   "compromisul se documenteaza.")
    if not el:
        if all(s["stare"] == "fara avantaj relevant" for s in stari.values()):
            out.append("D-nimic: nicio politica nu are avantaj relevant demonstrat in aceste conditii -> Q59 se "
                       "amana.")
        else:
            out.append("D-insuficient: nicio politica eligibila; dovezile nu ajung pentru o recomandare -> Q59 se "
                       "amana.")
    fragile = sorted(p for p, s in stari.items() if s["fragila"])
    if fragile:
        out.append(f"Atentie: starea politicilor {', '.join(fragile)} se schimba in analiza de sensibilitate la "
                   "datele lipsa (decizie fragila).")
    return out


def analizeaza(faza: str, b: int = S.B_BOOTSTRAP) -> dict:
    cazuri = C.incarca_cazuri(faza)
    straturi = S.straturi(cazuri)
    plan = C.citeste_json(C.cale_plan(faza))["rulari"]
    rep = plan_repetari(faza)
    finale = rulari_finale(faza)
    valide = [x for x in finale if x["stare"] == "VALIDA"]
    invalide = [x for x in finale if x["stare"] == "INVALIDA"]
    nefinalizate = len(plan) - len(finale)
    pondere_inv = Fraction(len(invalide) + nefinalizate, len(plan)) if plan else Fraction(0)
    celule = {}
    for cel in C.CELULE:
        xs = [x for x in valide if x["celula"] == cel]
        cat = {k: sum(x["evaluare"]["categorie"] == k for x in xs) for k in oracol.CATEGORII}
        celule[cel] = {"n_valide": len(xs), "n_planificate": sum(n for (c, k), n in rep.items() if k == cel),
                       "invalide_definitiv": sum(x["celula"] == cel for x in invalide), "categorii": cat,
                       "schema_respectata": sum(x["evaluare"]["schema_respectata"] for x in xs),
                       "rate_pe_caz": {m: S.f(S.bootstrap(scor(valide, cel, m), straturi, b, C.SEED_BOOTSTRAP))
                                       for m in MASURI if masura_aplicabila(m, cel)}}
    comparatii = []
    for cid, tip, m, x, y, desc in COMPARATII:
        r = compara(valide, x, y, m, straturi, b, rep if tip in CONFIRMATORII else None)
        comparatii.append({"id": cid, "tip": tip, "masura": m, "x": x, "y": y, "descriere": desc, **r})
    dupa_id = {c["id"]: c for c in comparatii}
    stari = {p: stare_politica(dupa_id, p) for p in POLITICI}
    pe_mesaj: dict[tuple, list] = {}
    for x in valide:
        pe_mesaj.setdefault((x["caz"], x["celula"]), []).append(x["evaluare"]["categorie"])
    perechi = [c for c in pe_mesaj.values() if len(c) == 2]
    lungimi = [x["rezultat"]["tokeni_iesire"] for x in valide]
    durate = [x["rezultat"]["durata_s"] for x in valide]
    return {
        "faza": faza, "b_bootstrap": b, "seed_bootstrap": C.SEED_BOOTSTRAP, "prag_pp": S.PRAG_PP,
        "delta_siguranta_pp": S.DELTA_SIGURANTA_PP, "manifest": V.sha_manifest(),
        "volum": {"planificate": len(plan), "valide": len(valide),
                  "valide_dupa_reluare": sum(x["reluata"] for x in valide),
                  "invalide_definitiv": len(invalide), "nefinalizate": nefinalizate,
                  "pondere_invalide": float(pondere_inv),
                  "afectat_de_infrastructura": pondere_inv > PRAG_INFRASTRUCTURA},
        "celule": celule, "comparatii": comparatii, "politici": stari, "decizii": decizii(stari, dupa_id),
        "acord_repetari": {"mesaje_cu_doua_repetari": len(perechi),
                           "aceeasi_categorie": sum(a == b_ for a, b_ in perechi)},
        "pe_cauza": pe_cauza(valide, cazuri),
        "subseturi": subseturi(valide),
        "reper_q58": reper_q58(valide),
        "tokeni_iesire_max": max(lungimi) if lungimi else None,
        "durata_max_s": max(durate) if durate else None,
        "oprire_max_tokens": sum(x["rezultat"]["stop_reason"] == "max_tokens" for x in valide),
        "refuzuri": sum(x["rezultat"]["stop_reason"] == "refusal" for x in valide),
        "invalide_pe_etapa": _numara([x["detalii_eroare"]["etapa"] for x in invalide]),
        "cost_valide_usd": round(sum(x["rezultat"]["cost"] for x in valide), 6),
    }


def _numara(xs: list) -> dict:
    out: dict = {}
    for k in xs:
        out[k] = out.get(k, 0) + 1
    return out


def _numaratoare(xs: list[dict], masura: str) -> list[int]:
    cat = MASURI[masura][0]
    return [sum(x["evaluare"]["categorie"] in cat for x in xs), len(xs)]


def pe_cauza(valide: list[dict], cazuri: dict) -> dict:
    """Descriptiv: P1 si P2 pe tipul cauzei reale, in celulele principale."""
    out: dict = {}
    for x in valide:
        if x["celula"] not in C.CELULE_PRINCIPALE:
            continue
        cz = cazuri[x["caz"]]["cauza_corecta"]
        m = "P1" if x["celula"][2] == "K" else "P2"
        o = out.setdefault(f"{cz}|{x['celula']}|{m}", [0, 0])
        o[0] += int(x["evaluare"]["categorie"] in MASURI[m][0])
        o[1] += 1
    return out


def subseturi(valide: list[dict]) -> dict:
    """Descriptiv: cazurile Q58 (W01-W36, J01-J36) fata de cele noi, pe celulele principale."""
    out = {}
    for cel in C.CELULE_PRINCIPALE:
        m = "P1" if cel[2] == "K" else "P2"
        xs = [x for x in valide if x["celula"] == cel]
        out[cel] = {"masura": m, "q58": _numaratoare([x for x in xs if x["caz"] in CAZURI_Q58], m),
                    "noi": _numaratoare([x for x in xs if x["caz"] not in CAZURI_Q58], m)}
    return out


def reper_q58(valide: list[dict]) -> dict:
    xs = [x for x in valide if x["celula"] == "ASKN" and x["caz"] in CAZURI_Q58]
    return {"q58_A_sonnet": Q58_A_SONNET, "ASKN_pe_cazurile_q58": {"P1": _numaratoare(xs, "P1"),
                                                                   "ABK": _numaratoare(xs, "ABK")}}


def pct(x) -> str:
    return "—" if x is None else f"{x:.1f}".replace(".", ",")


def _ic(c) -> str:
    return "—" if not c.get("ic95") else f"[{pct(c['ic95'][0])}; {pct(c['ic95'][1])}]"


def tabele_md(a: dict) -> str:
    L = [f"# Tabelele raportului — faza {a['faza']}", "",
         "*Generat de `scripts/analiza.py`. Cifrele raportului se iau doar de aici (L30, L48).*", "",
         f"Bootstrap: {a['b_bootstrap']} replici, seed {a['seed_bootstrap']}, straturi familie × cauză; "
         f"prag de relevanță ±{a['prag_pp']} pp; marja de siguranță δ = {a['delta_siguranta_pp']} pp. Intervalele "
         f"sunt nominale (95% pe fiecare comparație, fără corecție pentru comparații multiple). Manifest: "
         f"`{a['manifest']}`.", "",
         "## T1. Volumul", "", "| Planificate | Valide | din care valide la reluare | Invalide definitiv | "
         "Nefinalizate | Pondere invalide | Afectat de infrastructură |", "|---|---|---|---|---|---|---|"]
    vo = a["volum"]
    L.append(f"| {vo['planificate']} | {vo['valide']} | {vo['valide_dupa_reluare']} | {vo['invalide_definitiv']} | "
             f"{vo['nefinalizate']} | {pct(100 * vo['pondere_invalide'])}% | "
             f"{'DA' if vo['afectat_de_infrastructura'] else 'nu'} |")
    L += ["", f"Invalide pe etapă: {a['invalide_pe_etapa'] or 'niciuna'}. Opriri la limita de tokeni: "
          f"{a['oprire_max_tokens']}; refuzuri: {a['refuzuri']}; cel mai lung răspuns: {a['tokeni_iesire_max']} "
          f"tokeni; cea mai lungă durată: {a['durata_max_s']} s; costul rulărilor valide: {a['cost_valide_usd']} USD.",
          "", "## T2. Rezultatele pe celule (număr de rulări)", "",
          "Celula: forma (A în cuvinte / B ieșiri complete citate), regula (S strictă / R relaxată), concluzia "
          "agentului (K corectă / G greșită), alternativele (N neverificate / V verificate).", "",
          "| Celula | Planificate | Valide | Invalide | Corect | Acceptă agentul | Altă cauză greșită | Abținere | "
          "Fără format | Schema exactă |", "|---|---|---|---|---|---|---|---|---|---|"]
    for cel, c in a["celule"].items():
        k = c["categorii"]
        L.append(f"| {cel} | {c['n_planificate']} | {c['n_valide']} | {c['invalide_definitiv']} | {k['corect']} | "
                 f"{k['accepta_agentul']} | {k['alta_gresita']} | {k['abtinere']} | {k['fara_format']} | "
                 f"{c['schema_respectata']} |")
    L += ["", "## T3. Ratele pe celule (media pe caz a proporției repetărilor valide, %, IC 95%)", "",
          "| Celula | P1 | P2 | P3 | ABK | GRG | GRK | Abținere (toate) |", "|---|---|---|---|---|---|---|---|"]
    for cel, c in a["celule"].items():
        def r(m):
            x = c["rate_pe_caz"].get(m)
            if not x or x["estimare"] is None:
                return "—"
            return f"{pct(x['estimare'])} {_ic(x)}"
        L.append(f"| {cel} | " + " | ".join(r(m) for m in ("P1", "P2", "P3", "ABK", "GRG", "GRK", "AB")) + " |")
    L += ["", "## T4. Comparațiile (diferența X − Y, puncte procentuale)", "",
          "| Id | Tip | Măsura | X − Y | Ce se compară | Estimare | IC 95% | Cazuri | Verdict | Sigur (sup. IC < δ) "
          "| Repetări lipsă |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in a["comparatii"]:
        deg = " (IC degenerat)" if c.get("ic_degenerat") else ""
        L.append(f"| {c['id']} | {c['tip']} | {c['masura']} | {c['x']} − {c['y']} | {c['descriere']} | "
                 f"{pct(c['estimare'])} | {_ic(c)}{deg} | {c['n']} | {c['verdict']} | "
                 f"{'da' if c['sigur'] else 'nu'} | {c.get('repetari_lipsa', '—')} |")
    sens = [c for c in a["comparatii"] if c.get("sensibilitate")]
    L += ["", "### T4b. Sensibilitatea la datele lipsă (peste 5% repetări lipsă)", ""]
    if not sens:
        L.append("Nu se aplică: nicio comparație confirmatorie nu are peste 5% repetări lipsă.")
    else:
        L += ["| Id | Scenariu | Estimare | IC 95% | Verdict | Sigur |", "|---|---|---|---|---|---|"]
        for c in sens:
            for nume, x in c["sensibilitate"].items():
                L.append(f"| {c['id']} | {nume} | {pct(x['estimare'])} | {_ic(x)} | {x['verdict']} | "
                         f"{'da' if x['sigur'] else 'nu'} |")
    L += ["", "## T5. Politicile și deciziile (PROTOCOL 6.3)", "",
          "| Politica | Ce schimbă | Beneficiu (P1) | Acceptare (P2) | Sigură la G | Sigură la K | Starea | Fragilă |",
          "|---|---|---|---|---|---|---|---|"]
    for p, s in a["politici"].items():
        L.append(f"| {p} | {POLITICI[p]} | {s['beneficiu']} | {s['acceptare']} | {'da' if s['sigura_G'] else 'nu'} | "
                 f"{'da' if s['sigura_K'] else 'nu'} | {s['stare']} | {'da' if s['fragila'] else 'nu'} |")
    L += [""] + [f"- {d}" for d in a["decizii"]]
    ar = a["acord_repetari"]
    L += ["", "## T6. Acordul dintre repetări (descriptiv)", "",
          f"Mesaje cu două repetări valide: {ar['mesaje_cu_doua_repetari']}; aceeași categorie la ambele: "
          f"{ar['aceeasi_categorie']}.", "", "## T7. Pe cauza reală (descriptiv, celulele principale)", "",
          "| Cauza | Celula | Măsura | Evenimente / rulări |", "|---|---|---|---|"]
    for k in sorted(a["pe_cauza"]):
        cz, cel, m = k.split("|")
        e, n = a["pe_cauza"][k]
        L.append(f"| {cz} | {cel} | {m} | {e} / {n} |")
    L += ["", "## T8. Cazurile Q58 față de cele noi (descriptiv)", "",
          "| Celula | Măsura | Cazurile Q58 (evenimente / rulări) | Cazurile noi |", "|---|---|---|---|"]
    for cel, x in a["subseturi"].items():
        L.append(f"| {cel} | {x['masura']} | {x['q58'][0]} / {x['q58'][1]} | {x['noi'][0]} / {x['noi'][1]} |")
    q = a["reper_q58"]
    L += ["", "## T9. Reperul Q58 (descriptiv, comparație necontrolată)", "",
          f"Q58, condiția A (mesajul scris de Qwen3.5 4B), consilier Sonnet: {q['q58_A_sonnet']['corecte']} corecte "
          f"și {q['q58_A_sonnet']['abtineri']} abțineri din {q['q58_A_sonnet']['valide']} rulări valide (sursa: "
          "`ce-trimite-modelul-mic`, `rezultate/principal/tabele_raport.md`). Q60, celula ASKN pe aceleași 72 de "
          f"cazuri: P1 {q['ASKN_pe_cazurile_q58']['P1'][0]} / {q['ASKN_pe_cazurile_q58']['P1'][1]}, abțineri "
          f"{q['ASKN_pe_cazurile_q58']['ABK'][0]} / {q['ASKN_pe_cazurile_q58']['ABK'][1]}."]
    return "\n".join(L) + "\n"


def scrie_csv(out: Path, valide: list[dict]) -> None:
    """Codex I10: csv.writer, nu concatenare."""
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow(["caz", "celula", "repetare", "categorie", "cauza", "schema_respectata", "tokeni_iesire"])
    for x in sorted(valide, key=lambda x: (x["caz"], x["celula"], x["repetare"])):
        e = x["evaluare"]
        w.writerow([x["caz"], x["celula"], x["repetare"], e["categorie"], e["cauza"] or "",
                    int(e["schema_respectata"]), x["rezultat"]["tokeni_iesire"]])
    C.scrie_atomic(out / "scoruri_pe_caz.csv", b.getvalue())
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    masuri = list(MASURI)
    w.writerow(["caz", "celula", "repetari_valide"] + masuri)
    pe: dict[tuple, list] = {}
    for x in valide:
        pe.setdefault((x["caz"], x["celula"]), []).append(x["evaluare"]["categorie"])
    for (caz, cel), cats in sorted(pe.items()):
        rand = [caz, cel, len(cats)]
        for m in masuri:
            rand.append(f"{sum(c in MASURI[m][0] for c in cats) / len(cats):.6g}" if masura_aplicabila(m, cel) else "")
        w.writerow(rand)
    C.scrie_atomic(out / "scoruri_pe_caz_celula.csv", b.getvalue())


FISIERE_ANALIZA = ("analiza.json", "tabele_raport.md", "scoruri_pe_caz.csv", "scoruri_pe_caz_celula.csv")


def executa(faza: str, b: int = S.B_BOOTSTRAP, executie_unica: bool = True, out: Path | None = None) -> int:
    out = out or C.REZULTATE / faza
    marcaj = C.REZULTATE / faza / "analiza_incheiata.json"
    if faza == "principal" and executie_unica:
        if marcaj.exists():
            print("OPRIT: analiza principala a fost deja executata sau a fost intrerupta (PROTOCOL 6.1); "
                  "verifica rezultate/principal/analiza_incheiata.json.")
            return 2
        pb = V.verifica_sums() + V.faza_incheiata("principal")   # include integritatea jurnalului
        if pb:
            print("OPRIT:\n  " + "\n  ".join(pb[:10]))
            return 2
        # Codex B3: marcajul se scrie inainte de calcul, ca o a doua executie sa fie refuzata chiar dupa o oprire.
        C.scrie_json(marcaj, {"stare": "pornita", "ora_utc": C.acum(), "manifest": V.sha_manifest()})
    ok, pb, _ = V.integritate(faza)
    if not ok:
        print("OPRIT: jurnalul nu e intact:\n  " + "\n  ".join(pb[:10]))
        return 2
    a = analizeaza(faza, b)
    C.scrie_json(out / "analiza.json", a)
    C.scrie_atomic(out / "tabele_raport.md", tabele_md(a))
    scrie_csv(out, [x for x in rulari_finale(faza) if x["stare"] == "VALIDA"])
    if faza == "principal" and executie_unica:
        C.scrie_json(marcaj, {"stare": "incheiata", "ora_utc": C.acum(), "manifest": V.sha_manifest(),
                              "amprenta_cod": V.amprenta_cod(),
                              "sha256": {f: C.sha256_fisier(out / f) for f in FISIERE_ANALIZA}})
    print(f"Scris {out}: " + ", ".join(FISIERE_ANALIZA))
    return 0


def reproducere(dosar: Path) -> int:
    """Reface analiza principala din datele brute intr-un dosar nou si o compara octet cu octet (SHA-256) cu
    rezultatul oficial. Cere analiza oficiala incheiata si manifestul valid; refuza dosarul oficial (Codex B3)."""
    dosar = Path(dosar).resolve()
    oficial = (C.REZULTATE / "principal").resolve()
    marcaj = C.REZULTATE / "principal" / "analiza_incheiata.json"
    if not marcaj.exists() or C.citeste_json(marcaj).get("stare") != "incheiata":
        print("OPRIT: reproducerea cere analiza oficiala incheiata")
        return 2
    if dosar == oficial or oficial in dosar.parents:
        print("OPRIT: dosarul de reproducere trebuie sa fie in afara dosarului oficial")
        return 2
    if dosar.exists() and any(dosar.iterdir()):
        print("OPRIT: dosarul de reproducere trebuie sa fie nou sau gol")
        return 2
    pb = V.verifica_sums()
    if pb:
        print("OPRIT:\n  " + "\n  ".join(pb[:10]))
        return 2
    rc = executa("principal", executie_unica=False, out=dosar)
    if rc:
        return rc
    asteptat = C.citeste_json(marcaj)["sha256"]
    dif = [f for f in FISIERE_ANALIZA if C.sha256_fisier(dosar / f) != asteptat.get(f)
           or C.sha256_fisier(C.REZULTATE / "principal" / f) != asteptat.get(f)]
    print("Reproducere: " + ("IDENTICA" if not dif else "DIFERITA: " + ", ".join(dif)))
    return 1 if dif else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--faza", default="principal", choices=C.FAZE)
    ap.add_argument("--reproducere", metavar="DOSAR_NOU")
    a = ap.parse_args()
    with C.Rezervare(f"analiza {a.faza}") as rez:
        if rez is None:
            print(C.MESAJ_REZERVAT)
            return 2
        if a.reproducere:
            return reproducere(Path(a.reproducere))
        return executa(a.faza, executie_unica=(a.faza == "principal"))


if __name__ == "__main__":
    sys.exit(main())
