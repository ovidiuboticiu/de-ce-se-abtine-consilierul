"""Simularea volumului (PROTOCOL 5; L21, L26, L36). Inainte de audit si din nou inainte de inghetare.

python scripts/simulare_volum.py [--seturi 200] [--b 1000]

Pentru o comparatie intre doua celule (aceleasi 72 de cazuri, 2 repetari pe celula), genereaza seturi de date
simulate si le aplica ACEEASI functie de bootstrap si ACELEASI reguli de verdict ca analiza (statistica.py).
Modelul simulat: fiecare caz are o dificultate proprie (efect aleator pe scara logit, deviatia standard 1,2), comuna
celor doua celule; fiecare rulare e o extragere Bernoulli. Scenariile acopera rata de baza si efectul real
plauzibile (rata Y si diferenta X - Y in puncte procentuale, pe populatia de cazuri).
"""
from __future__ import annotations

import argparse
import math
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import statistica as S  # noqa: E402

SD_CAZ = 1.2
SCENARII = [(0.65, d) for d in (0, 5, 10, 15, 20, 30)] + [(0.25, d) for d in (0, 10, 20)] + [(0.90, d) for d in (0, 5)]


def _sig(x: float) -> float:
    return 1 / (1 + math.exp(-x))


def _logit(p: float) -> float:
    return math.log(p / (1 - p))


def deplasare(p_y: float, d_pp: float, rng: random.Random) -> float:
    """Deplasarea pe scara logit care da, in medie pe populatia de cazuri, diferenta d_pp (bisectie)."""
    u = [rng.gauss(0, SD_CAZ) for _ in range(20000)]
    a = _logit(p_y)
    tinta = sum(_sig(a + x) for x in u) / len(u) + d_pp / 100

    def medie(s):
        return sum(_sig(a + s + x) for x in u) / len(u)
    lo, hi = -10.0, 10.0
    for _ in range(60):
        mij = (lo + hi) / 2
        lo, hi = (mij, hi) if medie(mij) < tinta else (lo, mij)
    return (lo + hi) / 2


def plan_simulare(n: int, seturi: int, b: int) -> dict:
    return {"cazuri": n, "repetari": C.REPETARI["principal"], "seturi": seturi, "b": b, "sd_caz": SD_CAZ,
            "scenarii": [list(s) for s in SCENARII], "prag_pp": S.PRAG_PP, "seed": C.SEED_SIMULARE}


def simuleaza(seturi: int = 200, b: int = 1000) -> dict:
    cazuri = C.incarca_cazuri("principal")
    straturi = S.straturi(cazuri)
    ids = sorted(cazuri)
    rng = random.Random(C.SEED_SIMULARE)
    rep = C.REPETARI["principal"]
    rez = []
    for p_y, d in SCENARII:
        s = deplasare(p_y, d, rng)
        a = _logit(p_y)
        numar = {v: 0 for v in S.VERDICTE}
        latimi = []
        for k in range(seturi):
            u = {c: rng.gauss(0, SD_CAZ) for c in ids}
            x = {c: [int(rng.random() < _sig(a + s + u[c])) for _ in range(rep)] for c in ids}
            y = {c: [int(rng.random() < _sig(a + u[c])) for _ in range(rep)] for c in ids}
            dif = S.diferente(S.scor_pe_caz(x), S.scor_pe_caz(y))
            bs = S.bootstrap(dif, straturi, b, rng.randrange(1 << 30))
            numar[S.verdict(bs["estimare"], bs["ic95"])] += 1
            latimi.append(float(bs["ic95"][1] - bs["ic95"][0]))
        latimi.sort()
        rez.append({"rata_y": p_y, "efect_pp": d, "verdicte": {v: n / seturi for v, n in numar.items() if n},
                    "latime_ic_mediana_pp": round(latimi[len(latimi) // 2], 1)})
    return {"plan": plan_simulare(len(ids), seturi, b), "rezultate": rez}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seturi", type=int, default=200)
    ap.add_argument("--b", type=int, default=1000)
    a = ap.parse_args()
    r = simuleaza(a.seturi, a.b)
    C.scrie_json(C.REZULTATE / "simulare_volum.json", r)
    L = ["# Simularea volumului (PROTOCOL 5)", "",
         f"*Generat de `scripts/simulare_volum.py`: {r['plan']['cazuri']} de cazuri, {r['plan']['repetari']} repetări "
         f"pe celulă, {r['plan']['seturi']} de seturi simulate pe scenariu, {r['plan']['b']} replici bootstrap, "
         f"dificultatea cazului cu deviația standard {SD_CAZ} pe scara logit.*", "",
         "| Rata celulei Y | Efect real X − Y (pp) | Lățimea mediană a IC 95% (pp) | Practic fără efect | Crește | "
         "Scade | Neconcludent |", "|---|---|---|---|---|---|---|"]
    for x in r["rezultate"]:
        v = x["verdicte"]
        L.append(f"| {round(100 * x['rata_y'])}% | {x['efect_pp']} | {x['latime_ic_mediana_pp']} | "
                 + " | ".join(f"{round(100 * v.get(k, 0))}%" for k in ("practic fara efect", "creste", "scade",
                                                                      "neconcludent")) + " |")
    C.scrie_atomic(C.REZULTATE / "simulare_volum.md", "\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
