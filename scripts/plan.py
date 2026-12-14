"""Planurile rularilor (PROTOCOL 4.5): data/plan_<faza>.json.

python scripts/plan.py              # scrie planurile celor trei faze (determinist)
python scripts/plan.py --verifica   # compara planurile existente cu generatorul

O rulare = (caz, celula, repetare): un apel al consilierului. Ordinea e amestecata aleator pe toata faza (seed fix),
ca nicio celula sa nu ruleze grupat in timp. Fiecare rulare are amprenta SHA-256 a cererii (sistem + mesaj), ca
integritatea sa verifice ca s-a trimis exact textul planificat.
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import mesaje as M  # noqa: E402
import prompturi as P  # noqa: E402


def text_cerere(caz: dict, celula: str) -> str:
    return P.mesaj_consilier(caz, M.mesaj_agent(caz, celula), C.factori(celula)["regula"])


def amprenta_cerere(caz: dict, celula: str) -> str:
    return C.sha256_text(P.SYSTEM_CONSILIER + "\n\n" + text_cerere(caz, celula))


def verifica_suficienta(cazuri: dict) -> None:
    """Codex I6: fiecare mesaj planificat e verificat la generare; un mesaj nesuficient opreste generarea."""
    import verificator_mesaj as VM
    for c in cazuri.values():
        s, rb = VM.vizibil(c)
        for cel in C.CELULE:
            r = VM.citeste_mesaj(s, rb, M.mesaj_agent(c, cel))
            if r["determinata"] != c["corect"] or r["concluzie"] != M.eticheta_agent(c, cel):
                raise ValueError(f"mesaj nesuficient sau incoerent: {c['id']} {cel}: {r}")


def construieste_plan(faza: str) -> dict:
    cazuri = C.incarca_cazuri(faza, generator=True)
    verifica_suficienta(cazuri)
    rulari = []
    for cid in sorted(cazuri):
        for cel in C.CELULE:
            for r in range(1, C.REPETARI[faza] + 1):
                rulari.append({"id_rulare": f"{cid}-{cel}-r{r}", "caz": cid, "celula": cel, "repetare": r,
                               "sha256_prompt": amprenta_cerere(cazuri[cid], cel)})
    random.Random(C.SEED_ORDINE[faza]).shuffle(rulari)
    for i, x in enumerate(rulari, 1):
        x["ordine"] = i
    return {"faza": faza, "seed_ordine": C.SEED_ORDINE[faza], "consilier": C.CONSILIER,
            "repetari": C.REPETARI[faza], "celule": list(C.CELULE), "rulari": rulari}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verifica", action="store_true")
    a = ap.parse_args()
    rc = 0
    for f in C.FAZE:
        p = construieste_plan(f)
        if a.verifica:
            cale = C.cale_plan(f, generator=True)
            ok = cale.exists() and C.citeste_json(cale) == p
            print(("OK: " if ok else "DIFERIT: ") + cale.name)
            rc |= not ok
        else:
            C.scrie_json(C.cale_plan(f, generator=True), p)
            print(f"Scris {C.cale_plan(f, generator=True).relative_to(C.ROOT)}: {len(p['rulari'])} rulari")
    return rc


if __name__ == "__main__":
    sys.exit(main())
