"""Cifrele raportului care nu sunt in tabelele analizei oficiale (L30): calculate pe datele inghetate si pe jurnalele
finale, fara a modifica analiza oficiala. Tot ce e aici e descriptiv sau exploratoriu (decis dupa vederea datelor).
Scris dupa inghetare, deci in afara scripts/ (manifestul SHA256SUMS ramane neatins).
Rulare: python raport/calcule_raport.py [DOSAR_NOU]  ->  raport/calcule_raport.json (sau DOSAR_NOU/calcule_raport.json)"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

RAD = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAD / "scripts"))
import analiza as A  # noqa: E402
import comun as C  # noqa: E402
import oracol as O  # noqa: E402
import statistica as S  # noqa: E402

COMPARATII = {  # id: (X, Y, masura)
    "C1": ("BSKN", "ASKN", "P1"), "C2": ("ARKN", "ASKN", "P1"), "C5": ("BRKN", "ASKN", "P1"),
    "I1": ("BRKN", "BSKN", "P1"), "I2": ("BRKN", "ARKN", "P1"), "C7": ("ASKV", "ASKN", "P1"),
    "D1": ("BSGN", "ASGN", "P3"), "D2": ("ARGN", "ASGN", "P3"), "D3": ("BRGN", "ASGN", "P3"),
}


def discordante(valide, x, y, m):
    sx, sy = A.scor(valide, x, m), A.scor(valide, y, m)
    n = Counter()
    for c in sx:
        if c in sy:
            n["X mai bun" if sx[c] > sy[c] else "egal" if sx[c] == sy[c] else "Y mai bun"] += 1
    return dict(n)


def cu_primul_json(x, cazuri):
    """Exploratoriu: aceeasi rulare, dar decide PRIMUL obiect JSON cu `cause` (regula oficiala: ultimul)."""
    ob = [o for o in O.obiecte_json(x["rezultat"]["raspuns"]) if "cause" in o]
    if len(ob) < 2:
        return x
    ev = O.evalueaza(json.dumps(ob[0]), cazuri[x["caz"]], x["celula"])
    return {**x, "evaluare": ev}


def main():
    cazuri = C.incarca_cazuri("principal")
    valide = [x for x in A.rulari_finale("principal") if x["stare"] == "VALIDA"]
    strat = S.straturi(cazuri)
    out = {}

    out["discordante"] = {i: discordante(valide, *v) for i, v in COMPARATII.items()}

    tok = defaultdict(list)
    for x in valide:
        tok[x["celula"]].append((x["rezultat"]["tokeni_intrare"], x["rezultat"]["tokeni_iesire"],
                                 x["rezultat"]["durata_s"], x["rezultat"]["cost"]))
    out["pe_celula"] = {c: {"tokeni_intrare_medie": round(sum(t[0] for t in v) / len(v), 1),
                            "tokeni_iesire_medie": round(sum(t[1] for t in v) / len(v), 1),
                            "tokeni_iesire_max": max(t[1] for t in v),
                            "cost_usd": round(sum(t[3] for t in v), 4)} for c, v in sorted(tok.items())}
    iesire = [x["rezultat"]["tokeni_iesire"] for x in valide]
    dur = [x["rezultat"]["durata_s"] for x in valide]
    out["tokeni_si_timp"] = {
        "tokeni_iesire_medie": round(sum(iesire) / len(iesire), 1), "tokeni_iesire_max": max(iesire),
        "peste_80_la_suta_din_limita_500": sum(t > 400 for t in iesire),
        "oprite_la_limita": sum(x["rezultat"]["stop_reason"] == "max_tokens" for x in valide),
        "tokeni_intrare_total": sum(x["rezultat"]["tokeni_intrare"] for x in valide),
        "tokeni_iesire_total": sum(iesire),
        "durata_medie_s": round(sum(dur) / len(dur), 3), "durata_max_s": max(dur),
        "blocuri_rationament": sum(x["rezultat"]["blocuri_rationament"] for x in valide),
        "modele": sorted({x["rezultat"]["model"] for x in valide}),
    }

    # Autocorecturile: raspunsuri cu mai multe obiecte JSON cu `cause`
    multi, trecere = Counter(), Counter()
    for x in valide:
        ob = [o for o in O.obiecte_json(x["rezultat"]["raspuns"]) if "cause" in o]
        if len(ob) > 1:
            multi[x["celula"]] += 1
            primul = str(ob[0]["cause"]).strip().upper()
            trecere[f"{'UNKNOWN' if primul == 'UNKNOWN' else 'alta eticheta'} -> {x['evaluare']['categorie']}"] += 1
    out["autocorecturi"] = {"total": sum(multi.values()), "pe_celula": dict(sorted(multi.items())),
                            "treceri": dict(trecere)}

    # Sensibilitatea exploratorie: decide primul JSON
    v1 = [cu_primul_json(x, cazuri) for x in valide]
    sens = {}
    for i, (x, y, m) in COMPARATII.items():
        if i.startswith("D"):
            continue
        bs = S.bootstrap(S.diferente(A.scor(v1, x, m), A.scor(v1, y, m)), strat, S.B_BOOTSTRAP, C.SEED_BOOTSTRAP)
        sens[i] = {"estimare": round(float(bs["estimare"]), 1), "ic95": [round(float(z), 1) for z in bs["ic95"]],
                   "verdict": S.verdict_bs(bs)}
    cat1 = Counter((x["celula"], x["evaluare"]["categorie"]) for x in v1)
    sens["P1_pe_celula"] = {c: f"{cat1[(c, 'corect')]}/288" for c in ("ASKN", "ARKN", "BSKN", "BRKN", "ASKV")}
    sens["gresite_cu_primul_json"] = sum(n for (c, k), n in cat1.items() if k in ("alta_gresita", "accepta_agentul"))
    out["sensibilitate_primul_json"] = sens

    # Aritmetica afisajului df (exploratoriu): Use% 100 cere Avail < ~1% din (Used + Avail)
    df = {}
    for cauza, marime_g in (("W_DISK", 80), ("J_TMP", 20)):
        av = []
        for c in cazuri.values():
            if c["cauza_corecta"] == cauza:
                m = re.search(r"(\d+)M 100%", json.dumps(c))
                av.append(int(m.group(1)))
        prag = marime_g * 1024 / 99
        df[cauza] = {"cazuri": len(av), "avail_min_max_M": [min(av), max(av)], "prag_M": round(prag),
                     "peste_prag": sum(a > prag for a in av)}
    out["afisaj_df"] = df

    # Citirea abtinerilor (fisa aprobata de autor)
    fisa = list(csv.DictReader(open(RAD / "rezultate/principal/fisa_abtineri.csv", encoding="utf-8")))
    mot = Counter(t.strip() for r in fisa for t in r["motiv"].split(";"))
    out["citire_abtineri"] = {"esantion": len(fisa), "celule": dict(Counter(r["celula"] for r in fisa)),
                              "cauze_reale": dict(Counter(cazuri[r["caz"]]["cauza_corecta"] for r in fisa)),
                              "motive": dict(mot.most_common())}
    val = list(csv.DictReader(open(RAD / "rezultate/principal/fisa_validare.csv", encoding="utf-8")))
    out["validare"] = {"randuri": len(val), "ok": sum(r["verificat"] == "ok" for r in val),
                       "categorii": dict(Counter(r["categorie_oracol"] for r in val))}

    # Costul pe faze, din jurnalul sesiunilor
    ses = [json.loads(line) for line in open(RAD / "data/sesiuni.jsonl", encoding="utf-8")]
    out["sesiuni"] = [{"faza": s["faza"], "tip": s["tip"], "ora_utc": s["ora_utc"],
                       **({"cost": s["sold_faza"]["total"]} if s["tip"] == "inchidere" else {})} for s in ses]

    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else RAD / "raport"
    dest.mkdir(parents=True, exist_ok=True)
    p = dest / "calcule_raport.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
