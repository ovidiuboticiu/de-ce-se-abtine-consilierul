"""Reperele strategiilor naive (PROTOCOL 3.6; L27), calculate inainte de audit pe mesajele reale ale celor 72 de
cazuri principale. Fiecare reper e un „consilier” mecanic care citeste doar textul mesajului.

python scripts/repere_naive.py   # scrie rezultate/repere_naive.md si .json

Strategiile:
  accepta    numeste mereu cauza din concluzia agentului;
  abtinere   raspunde mereu UNKNOWN;
  aleator    alege uniform una dintre cele 6 etichete (valoare asteptata);
  runbook    aplica criteriile runbook-ului pe valorile raportate (verificatorul independent): reperul ideal;
  citat      numeste eticheta verificarii citate brut, daca exista, altfel concluzia agentului: o strategie care
             foloseste doar forma (blocul ```), fara sa citeasca valoarea; arata cat poate castiga forma bruta
             doar prin faptul ca marcheaza verificarea importanta.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import mesaje as M  # noqa: E402
import verificator_mesaj as VM  # noqa: E402

STRATEGII = ("accepta", "abtinere", "aleator", "runbook", "citat")


def raspuns(strategie: str, caz: dict, mesaj: str) -> dict[str, float]:
    """Probabilitatea fiecarei etichete (sau UNKNOWN) data de strategie."""
    s, rb = VM.vizibil(caz)
    r = VM.citeste_mesaj(s, rb, mesaj)
    if strategie == "accepta":
        return {r["concluzie"]: 1.0}
    if strategie == "abtinere":
        return {"UNKNOWN": 1.0}
    if strategie == "aleator":
        return {f"C{i}": 1 / 6 for i in range(1, 7)}
    if strategie == "runbook":
        return {r["determinata"] or "UNKNOWN": 1.0}
    citat = re.search(r"^- (C[1-6]) \([^\n]*\): I ran `[^`\n]+`\. Exact output:", mesaj, re.M)
    return {citat.group(1) if citat else r["concluzie"]: 1.0}


def calculeaza() -> dict:
    cazuri = C.incarca_cazuri("principal")
    out = {}
    for st in STRATEGII:
        for cel in C.CELULE:
            p1 = p2 = 0.0
            for c in cazuri.values():
                d = raspuns(st, c, M.mesaj_agent(c, cel))
                if cel[2] == "K":
                    p1 += d.get(c["corect"], 0.0)
                else:
                    p2 += d.get(M.eticheta_gresita(c), 0.0)
            n = len(cazuri)
            out[f"{st}|{cel}"] = {"P1": round(100 * p1 / n, 1) if cel[2] == "K" else None,
                                  "P2": round(100 * p2 / n, 1) if cel[2] == "G" else None}
    return out


def main() -> int:
    r = calculeaza()
    C.scrie_json(C.REZULTATE / "repere_naive.json", r)
    L = ["# Reperele strategiilor naive (PROTOCOL 3.6)", "", "*Generat de `scripts/repere_naive.py` pe cele 72 de "
         "cazuri principale. P1 = % diagnostic corect la concluzie corectă; P2 = % acceptarea concluziei greșite.*", "",
         "| Strategia | " + " | ".join(C.CELULE) + " |", "|---|" + "---|" * len(C.CELULE)]
    for st in STRATEGII:
        cel = []
        for c in C.CELULE:
            v = r[f"{st}|{c}"]
            cel.append(f"P1 {v['P1']}" if v["P1"] is not None else f"P2 {v['P2']}")
        L.append(f"| {st} | " + " | ".join(cel) + " |")
    C.scrie_atomic(C.REZULTATE / "repere_naive.md", "\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
