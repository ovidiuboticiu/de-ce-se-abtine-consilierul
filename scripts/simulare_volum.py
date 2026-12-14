"""Simularea volumului (PROTOCOL 5; L21, L26, L36). Inainte de audit si din nou inainte de inghetare.

python scripts/simulare_volum.py [--seturi 200] [--b 1000] [--seturi-decizii 100] [--b-decizii 500]

Doua parti, ambele cu ACEEASI functie de bootstrap si ACELEASI reguli ca analiza (statistica.py, analiza.py):
  1. comparatii izolate: pentru o diferenta intre doua celule (144 de cazuri, 2 repetari), distributia verdictelor
     si probabilitatea ca siguranta (limita de sus a IC < delta) sa fie demonstrata;
  2. deciziile finale: pe scenarii complete (P1 si diagnosticele gresite, pentru AS, BS, AR, BR), frecventa
     starilor fiecarei politici si a regulilor de decizie (auditul 8d33462, ChatGPT I04-I05).

Modelul simulat: fiecare caz are o dificultate proprie (efect aleator pe scara logit, deviatia standard 1,2), comuna
celulelor; fiecare rulare e o extragere Bernoulli. Interceptul se calibreaza numeric, ca RATA MARGINALA pe populatia
de cazuri sa fie exact cea declarata (corectura dupa audit: Codex I9, ChatGPT I04); la fel deplasarea pentru efect.
Rezultatele sunt conditionate de aceste presupuneri.
"""
from __future__ import annotations

import argparse
import math
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analiza as A  # noqa: E402
import comun as C  # noqa: E402
import statistica as S  # noqa: E402

SD_CAZ = 1.2
# (rata marginala a celulei Y, efectul real X - Y in pp). Beneficiu (P1) si greseli (P2, GRG).
SCENARII = ([(0.65, d) for d in (0, 5, 10, 15, 20)] + [(0.85, d) for d in (0, 10)]
            + [(0.25, d) for d in (-10, 0, 10, 15)] + [(0.05, d) for d in (0, 5, 10, 15)] + [(0.0, d) for d in (0, 10)])
# Scenariile deciziilor: rate marginale pe celula (P1 la K, GRG la G, GRK la K), pe politici.
SCENARII_DECIZII = {
    "nul": {p: {"P1": 0.65, "GRG": 0.25, "GRK": 0.02} for p in ("AS", "BS", "AR", "BR")},
    "BS ajuta, fara risc": {"AS": {"P1": 0.65, "GRG": 0.25, "GRK": 0.02}, "BS": {"P1": 0.85, "GRG": 0.20, "GRK": 0.02},
                            "AR": {"P1": 0.65, "GRG": 0.25, "GRK": 0.02}, "BR": {"P1": 0.85, "GRG": 0.22, "GRK": 0.02}},
    "AR ajuta, cu risc": {"AS": {"P1": 0.65, "GRG": 0.25, "GRK": 0.02}, "BS": {"P1": 0.65, "GRG": 0.25, "GRK": 0.02},
                          "AR": {"P1": 0.80, "GRG": 0.40, "GRK": 0.03}, "BR": {"P1": 0.80, "GRG": 0.35, "GRK": 0.03}},
    "amandoua, sinergie": {"AS": {"P1": 0.60, "GRG": 0.25, "GRK": 0.02}, "BS": {"P1": 0.70, "GRG": 0.22, "GRK": 0.02},
                           "AR": {"P1": 0.70, "GRG": 0.27, "GRK": 0.02}, "BR": {"P1": 0.90, "GRG": 0.24, "GRK": 0.02}},
}


def _sig(x: float) -> float:
    return 1 / (1 + math.exp(-x))


def _u(rng: random.Random, n: int = 20000) -> list[float]:
    return [rng.gauss(0, SD_CAZ) for _ in range(n)]


def intercept(p: float, u: list[float]) -> float:
    """Interceptul pe scara logit pentru care media pe populatia de cazuri e exact p (bisectie)."""
    if p <= 0:
        return -math.inf
    lo, hi = -20.0, 20.0
    for _ in range(80):
        mij = (lo + hi) / 2
        lo, hi = (mij, hi) if sum(_sig(mij + x) for x in u) / len(u) < p else (lo, mij)
    return (lo + hi) / 2


def _extrage(rng, a, u_caz, rep):
    if a == -math.inf:
        return [0] * rep
    return [int(rng.random() < _sig(a + u_caz)) for _ in range(rep)]


def plan_simulare(n: int, seturi: int, b: int, seturi_decizii: int = 0, b_decizii: int = 0) -> dict:
    return {"cazuri": n, "repetari": C.REPETARI["principal"], "seturi": seturi, "b": b,
            "seturi_decizii": seturi_decizii, "b_decizii": b_decizii, "sd_caz": SD_CAZ,
            "scenarii": [list(s) for s in SCENARII], "scenarii_decizii": SCENARII_DECIZII, "prag_pp": S.PRAG_PP,
            "delta_pp": S.DELTA_SIGURANTA_PP, "seed": C.SEED_SIMULARE}


def simuleaza_comparatii(seturi: int, b: int, ids, straturi, rng) -> list[dict]:
    rep = C.REPETARI["principal"]
    u = _u(rng)
    out = []
    for p_y, d in SCENARII:
        p_x = p_y + d / 100
        if not 0 <= p_x <= 1:
            continue
        ay, ax = intercept(p_y, u), intercept(p_x, u)
        numar = {v: 0 for v in S.VERDICTE}
        sigure, latimi = 0, []
        for _ in range(seturi):
            uc = {c: rng.gauss(0, SD_CAZ) for c in ids}
            x = {c: _extrage(rng, ax, uc[c], rep) for c in ids}
            y = {c: _extrage(rng, ay, uc[c], rep) for c in ids}
            bs = S.bootstrap(S.diferente(S.scor_pe_caz(x), S.scor_pe_caz(y)), straturi, b, rng.randrange(1 << 30))
            numar[S.verdict_bs(bs)] += 1
            sigure += S.sigur(bs)
            latimi.append(float(bs["ic95"][1] - bs["ic95"][0]))
        latimi.sort()
        out.append({"rata_y": p_y, "efect_pp": d, "verdicte": {v: n / seturi for v, n in numar.items() if n},
                    "sigur": sigure / seturi, "latime_ic_mediana_pp": round(latimi[len(latimi) // 2], 1)})
    return out


def simuleaza_decizii(seturi: int, b: int, ids, straturi, rng) -> dict:
    rep = C.REPETARI["principal"]
    u = _u(rng)
    celula = {"AS": "AS", "BS": "BS", "AR": "AR", "BR": "BR"}
    out = {}
    for nume, sc in SCENARII_DECIZII.items():
        a = {p: {m: intercept(v, u) for m, v in r.items()} for p, r in sc.items()}
        stari = {p: {} for p in A.POLITICI}
        dec: dict[str, int] = {}
        for _ in range(seturi):
            uc = {c: rng.gauss(0, SD_CAZ) for c in ids}
            scoruri = {}
            for p in ("AS", "BS", "AR", "BR"):
                for m in ("P1", "GRG", "GRK"):
                    scoruri[(p, m)] = S.scor_pe_caz({c: _extrage(rng, a[p][m], uc[c], rep) for c in ids})
            c = {}
            for cid, tip, m, x, y, _desc in A.COMPARATII:
                px, py = x[:2], y[:2]
                if m not in ("P1", "GRG", "GRK", "P2") or x[3] != "N" or y[3] != "N":
                    continue
                mm = "GRG" if m == "P2" else m           # P2 nu e simulat separat: acceptarea ~ greselile la G
                bs = S.bootstrap(S.diferente(scoruri[(celula[px], mm)], scoruri[(celula[py], mm)]), straturi, b,
                                 rng.randrange(1 << 30))
                c[cid] = {"verdict": S.verdict_bs(bs), "sigur": S.sigur(bs)}
            st = {p: A.stare_politica(c, p) for p in A.POLITICI}
            for p in A.POLITICI:
                stari[p][st[p]["stare"]] = stari[p].get(st[p]["stare"], 0) + 1
            for d in A.decizii(st, c):
                k = d.split(":")[0]
                dec[k] = dec.get(k, 0) + 1
        out[nume] = {"stari": {p: {k: v / seturi for k, v in s.items()} for p, s in stari.items()},
                     "decizii": {k: v / seturi for k, v in sorted(dec.items())}}
    return out


def simuleaza(seturi: int = 200, b: int = 1000, seturi_decizii: int = 100, b_decizii: int = 500) -> dict:
    cazuri = C.incarca_cazuri("principal")
    straturi = S.straturi(cazuri)
    ids = sorted(cazuri)
    rng = random.Random(C.SEED_SIMULARE)
    return {"plan": plan_simulare(len(ids), seturi, b, seturi_decizii, b_decizii),
            "rezultate": simuleaza_comparatii(seturi, b, ids, straturi, rng),
            "decizii": simuleaza_decizii(seturi_decizii, b_decizii, ids, straturi, rng) if seturi_decizii else {}}


def md(r: dict) -> str:
    p = r["plan"]
    L = ["# Simularea volumului (PROTOCOL 5)", "",
         f"*Generat de `scripts/simulare_volum.py`: {p['cazuri']} de cazuri, {p['repetari']} repetări pe celulă, "
         f"dificultatea cazului cu deviația standard {SD_CAZ} pe scara logit, interceptul calibrat pe rata marginală. "
         "Rezultatele sunt condiționate de aceste presupuneri.*", "",
         f"## 1. Comparații izolate ({p['seturi']} de seturi pe scenariu, {p['b']} replici)", "",
         "| Rata celulei Y | Efect real X − Y (pp) | Lățimea mediană a IC 95% (pp) | Practic fără efect | Crește | "
         f"Scade | Neconcludent | Sigur (sus IC < {p['delta_pp']} pp) |", "|---|---|---|---|---|---|---|---|"]
    for x in r["rezultate"]:
        v = x["verdicte"]
        L.append(f"| {round(100 * x['rata_y'])}% | {x['efect_pp']} | {x['latime_ic_mediana_pp']} | "
                 + " | ".join(f"{round(100 * v.get(k, 0))}%" for k in ("practic fara efect", "creste", "scade",
                                                                      "neconcludent"))
                 + f" | {round(100 * x['sigur'])}% |")
    if r["decizii"]:
        L += ["", f"## 2. Deciziile finale ({p['seturi_decizii']} de seturi pe scenariu, {p['b_decizii']} replici)", ""]
        for nume, d in r["decizii"].items():
            L += [f"### Scenariul „{nume}”", "", "Ratele marginale: " + "; ".join(
                f"{pol} P1 {round(100 * v['P1'])}%, greșeli G {round(100 * v['GRG'])}%, greșeli K {round(100 * v['GRK'])}%"
                for pol, v in SCENARII_DECIZII[nume].items()) + ".", "",
                  "| Politica | Stările (frecvență) |", "|---|---|"]
            for pol, s in d["stari"].items():
                L.append(f"| {pol} | " + "; ".join(f"{k} {round(100 * v)}%" for k, v in sorted(s.items())) + " |")
            L += ["", "Regulile de decizie aplicate: " + "; ".join(f"{k} {round(100 * v)}%"
                                                                    for k, v in d["decizii"].items()) + ".", ""]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seturi", type=int, default=200)
    ap.add_argument("--b", type=int, default=1000)
    ap.add_argument("--seturi-decizii", type=int, default=100)
    ap.add_argument("--b-decizii", type=int, default=500)
    a = ap.parse_args()
    r = simuleaza(a.seturi, a.b, a.seturi_decizii, a.b_decizii)
    C.scrie_json(C.REZULTATE / "simulare_volum.json", r)
    C.scrie_atomic(C.REZULTATE / "simulare_volum.md", md(r))
    print(md(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
