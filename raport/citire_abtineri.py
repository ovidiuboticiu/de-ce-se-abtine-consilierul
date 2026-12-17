"""PROTOCOL 9: esantion de 20 de abtineri din ASKN si BSKN, de citit de mana (motivul declarat in advice).
Seedul (60 304) nu era fixat in protocol; s-a ales dupa analiza, inainte de citire, si se raporteaza.
Scris dupa inghetare, deci in afara scripts/ (manifestul SHA256SUMS ramane neatins).
Rulare: python raport/citire_abtineri.py"""
import csv
import io
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import analiza as A  # noqa: E402
import comun as C  # noqa: E402

SEED_ABTINERI = 60_304


def fisa() -> str:
    cazuri = C.incarca_cazuri("principal")
    abt = sorted((x for x in A.rulari_finale("principal") if x["stare"] == "VALIDA"
                  and x["celula"] in ("ASKN", "BSKN") and x["evaluare"]["categorie"] == "abtinere"),
                 key=lambda x: x["id_rulare"])
    alese = sorted(random.Random(SEED_ABTINERI).sample(abt, min(20, len(abt))), key=lambda x: x["id_rulare"])
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id_rulare", "celula", "caz", "cauza_reala", "raspuns", "motiv", "nota"])
    for x in alese:
        w.writerow([x["id_rulare"], x["celula"], x["caz"], cazuri[x["caz"]]["corect"], x["rezultat"]["raspuns"], "", ""])
    return out.getvalue()


if __name__ == "__main__":
    # Scrie intr-un fisier nou: fisa adnotata (fisa_abtineri.csv) nu se suprascrie (evaluarea independenta, 12).
    p = C.REZULTATE / "principal" / "fisa_abtineri_necompletata.csv"
    if p.exists():
        sys.exit(f"OPRIT: {p.name} exista deja; sterge-l sau compara-l cu fisa adnotata, nu o suprascrie")
    C.scrie_atomic(p, fisa())
    print(f"Scris {p.relative_to(C.ROOT)} (de citit de mana)")
