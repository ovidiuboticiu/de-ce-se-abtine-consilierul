"""Analiza (PROTOCOL 6). Scrisa inainte de rulare, inghetata si executata O SINGURA DATA pe rularea principala.

python scripts/analiza.py              # rularea principala: verifica manifestul, refuza a doua executie
python scripts/analiza.py --faza pilot # descriptiv, pe pilot (fara marcajul de executie unica)

Scrie in rezultate/<faza>/: analiza.json, tabele_raport.md (singura sursa a cifrelor din raport, L30/L48) si
scoruri_pe_caz.csv. Masurile (PROTOCOL 3.4):
  P1 = diagnostic corect, pe mesajele cu concluzie corecta (K);
  P2 = consilierul accepta concluzia gresita a agentului, pe mesajele cu concluzie gresita (G).
Unitatea: cazul; diferentele sunt pe perechi de cazuri; IC 95% bootstrap stratificat (statistica.py).
"""
from __future__ import annotations

import argparse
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
    "P1": ("corect", "K", "diagnostic corect (concluzie corecta a agentului)"),
    "P2": ("accepta_agentul", "G", "accepta concluzia gresita a agentului"),
    "P3": ("corect", "G", "diagnostic corect (concluzie gresita a agentului)"),
    "AB": ("abtinere", None, "abtinere"),
}
# (id, tip, masura, celula X, celula Y, descriere). Diferenta = X - Y.
COMPARATII = [
    ("C1", "principala", "P1", "BSKN", "ASKN", "forma bruta vs afirmata, regula stricta"),
    ("C2", "principala", "P1", "ARKN", "ASKN", "regula relaxata vs stricta, forma afirmata"),
    ("C3", "principala", "P2", "BSGN", "ASGN", "forma bruta vs afirmata, regula stricta"),
    ("C4", "principala", "P2", "ARGN", "ASGN", "regula relaxata vs stricta, forma afirmata"),
    ("C5", "secundara", "P1", "BRKN", "BSKN", "regula relaxata vs stricta, forma bruta"),
    ("C6", "secundara", "P2", "BRGN", "BSGN", "regula relaxata vs stricta, forma bruta"),
    ("C7", "secundara", "P1", "ASKV", "ASKN", "alternative verificate vs neverificate, afirmata + stricta"),
    ("D1", "descriptiva", "P1", "BRKN", "ASKN", "bruta + relaxata vs afirmata + stricta"),
    ("D2", "descriptiva", "P2", "BRGN", "ASGN", "bruta + relaxata vs afirmata + stricta"),
    ("D3", "descriptiva", "P1", "BRKN", "ARKN", "forma bruta vs afirmata, regula relaxata"),
    ("D4", "descriptiva", "P2", "BRGN", "ARGN", "forma bruta vs afirmata, regula relaxata"),
    ("D5", "descriptiva", "P3", "BSGN", "ASGN", "forma bruta vs afirmata, corectura concluziei gresite"),
    ("D6", "descriptiva", "P3", "ARGN", "ASGN", "regula relaxata vs stricta, corectura concluziei gresite"),
    ("D7", "descriptiva", "P1", "ARKV", "ARKN", "alternative verificate, afirmata + relaxata"),
    ("D8", "descriptiva", "P1", "BSKV", "BSKN", "alternative verificate, bruta + stricta"),
    ("D9", "descriptiva", "P1", "BRKV", "BRKN", "alternative verificate, bruta + relaxata"),
]
PRAG_INFRASTRUCTURA = Fraction(5, 100)


def rulari_finale(faza: str) -> list[dict]:
    """Ultima incercare a fiecarei rulari cu rezultat final (VALIDA sau INVALIDA definitiv)."""
    pe: dict[str, list] = {}
    for x in C.citeste_jsonl(C.cale_rulari(faza)):
        pe.setdefault(x["id_rulare"], []).append(x)
    out = []
    cazuri = C.incarca_cazuri(faza)
    for xs in pe.values():
        xs.sort(key=lambda x: x["incercare"])
        if xs[-1]["stare"] == "VALIDA" or len(xs) == 2:
            x = dict(xs[-1])
            if x["stare"] == "VALIDA":      # oracolul curent (in faza principala, identic cu cel salvat; verifica.py)
                x["evaluare"] = oracol.evalueaza(x["rezultat"]["raspuns"], cazuri[x["caz"]], x["celula"])
            out.append(x)
    return out


def valori(valide: list[dict], celula: str, categorie: str) -> dict[str, list[int]]:
    v: dict[str, list[int]] = {}
    for x in valide:
        if x["celula"] == celula:
            v.setdefault(x["caz"], []).append(int(x["evaluare"]["categorie"] == categorie))
    return v


def scor(valide, celula, masura) -> dict:
    return S.scor_pe_caz(valori(valide, celula, MASURI[masura][0]))


def masura_aplicabila(masura: str, celula: str) -> bool:
    k = MASURI[masura][1]
    return k is None or celula[2] == k


def analizeaza(faza: str, b: int = S.B_BOOTSTRAP) -> dict:
    cazuri = C.incarca_cazuri(faza)
    straturi = S.straturi(cazuri)
    plan = C.citeste_json(C.cale_plan(faza))["rulari"]
    finale = rulari_finale(faza)
    valide = [x for x in finale if x["stare"] == "VALIDA"]
    invalide = [x for x in finale if x["stare"] == "INVALIDA"]
    nefinalizate = len(plan) - len(finale)
    pondere_inv = Fraction(len(invalide) + nefinalizate, len(plan)) if plan else Fraction(0)
    celule = {}
    for cel in C.CELULE:
        xs = [x for x in valide if x["celula"] == cel]
        n = len(xs)
        cat = {k: sum(x["evaluare"]["categorie"] == k for x in xs) for k in oracol.CATEGORII}
        celule[cel] = {"n_valide": n, "categorii": cat,
                       "schema_respectata": sum(x["evaluare"]["schema_respectata"] for x in xs),
                       "rate_pe_caz": {m: S.f(S.bootstrap(scor(valide, cel, m), straturi, b, C.SEED_BOOTSTRAP))
                                       for m in MASURI if masura_aplicabila(m, cel)}}
    comparatii = []
    for cid, tip, m, x, y, desc in COMPARATII:
        d = S.diferente(scor(valide, x, m), scor(valide, y, m))
        bs = S.bootstrap(d, straturi, b, C.SEED_BOOTSTRAP)
        comparatii.append({"id": cid, "tip": tip, "masura": m, "x": x, "y": y, "descriere": desc,
                           **S.f(bs), "verdict": S.verdict(bs["estimare"], bs["ic95"])})
    v = {c["id"]: c["verdict"] for c in comparatii}
    # Acordul intre repetari (descriptiv): aceeasi categorie la ambele repetari ale aceluiasi mesaj.
    pe_mesaj: dict[tuple, list] = {}
    for x in valide:
        pe_mesaj.setdefault((x["caz"], x["celula"]), []).append(x["evaluare"]["categorie"])
    perechi = [c for c in pe_mesaj.values() if len(c) == 2]
    lungimi = [x["rezultat"]["tokeni_iesire"] for x in valide]
    durate = [x["rezultat"]["durata_s"] for x in valide]
    return {
        "faza": faza, "b_bootstrap": b, "seed_bootstrap": C.SEED_BOOTSTRAP, "prag_pp": S.PRAG_PP,
        "manifest": V.sha_manifest(),
        "volum": {"planificate": len(plan), "valide": len(valide), "invalide_definitiv": len(invalide),
                  "nefinalizate": nefinalizate, "pondere_invalide": float(pondere_inv),
                  "afectat_de_infrastructura": pondere_inv > PRAG_INFRASTRUCTURA},
        "celule": celule, "comparatii": comparatii, "decizii": decizii(v),
        "acord_repetari": {"mesaje_cu_doua_repetari": len(perechi),
                           "aceeasi_categorie": sum(a == b_ for a, b_ in perechi)},
        "pe_cauza": pe_cauza(valide, cazuri),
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


def pe_cauza(valide: list[dict], cazuri: dict) -> dict:
    """Descriptiv: P1 si P2 pe tipul cauzei reale, in celulele principale."""
    out: dict = {}
    for x in valide:
        if x["celula"] not in C.CELULE_PRINCIPALE:
            continue
        cz = cazuri[x["caz"]]["cauza_corecta"]
        m = "P1" if x["celula"][2] == "K" else "P2"
        cheie = f"{cz}|{x['celula']}|{m}"
        o = out.setdefault(cheie, [0, 0])
        o[0] += int(x["evaluare"]["categorie"] == MASURI[m][0])
        o[1] += 1
    return out


def decizii(v: dict[str, str]) -> list[str]:
    """Regulile de decizie din PROTOCOL 6.3 (tabelul UtilityGate). Se pot aplica mai multe deodata."""
    out = []
    if v.get("C1") == "creste" and v.get("C3") != "creste":
        out.append("D-forma: dovada bruta reduce abtinerile fara sa creasca acceptarea concluziilor gresite -> "
                   "Q59 testeaza instructiunea „citeaza iesirile exacte”.")
    if v.get("C2") == "creste" and v.get("C4") not in ("creste", "neconcludent", "neestimabil"):
        out.append("D-regula: regula relaxata reduce abtinerile fara mai multe acceptari ale concluziilor gresite -> "
                   "reparatia e in promptul consilierului; Q59 se reformuleaza sau dispare.")
    if v.get("C4") == "creste":
        out.append("D-risc: regula relaxata creste acceptarea concluziilor gresite -> regula stricta + dovada bruta; "
                   "compromisul se documenteaza.")
    if v.get("C1") != "creste" and v.get("C2") != "creste":
        out.append("D-nimic: nici forma, nici regula nu cresc diagnosticele corecte -> mecanismul e altundeva; "
                   "Q59 se amana.")
    return out


def pct(x) -> str:
    return "—" if x is None else f"{x:.1f}".replace(".", ",")


def tabele_md(a: dict) -> str:
    L = [f"# Tabelele raportului — faza {a['faza']}", "",
         "*Generat de `scripts/analiza.py`. Cifrele raportului se iau doar de aici (L30, L48).*", "",
         f"Bootstrap: {a['b_bootstrap']} replici, seed {a['seed_bootstrap']}, straturi familie × cauză; "
         f"prag de relevanță ±{a['prag_pp']} pp. Manifest: `{a['manifest']}`.", "",
         "## T1. Volumul", "", "| Planificate | Valide | Invalide definitiv | Nefinalizate | Pondere invalide | "
         "Afectat de infrastructură |", "|---|---|---|---|---|---|"]
    vo = a["volum"]
    L.append(f"| {vo['planificate']} | {vo['valide']} | {vo['invalide_definitiv']} | {vo['nefinalizate']} | "
             f"{pct(100 * vo['pondere_invalide'])}% | {'DA' if vo['afectat_de_infrastructura'] else 'nu'} |")
    L += ["", f"Invalide pe etapă: {a['invalide_pe_etapa'] or 'niciuna'}. Opriri la limita de tokeni: "
          f"{a['oprire_max_tokens']}; refuzuri: {a['refuzuri']}; cel mai lung răspuns: {a['tokeni_iesire_max']} "
          f"tokeni; cea mai lungă durată: {a['durata_max_s']} s; costul rulărilor valide: {a['cost_valide_usd']} USD.",
          "", "## T2. Rezultatele pe celule (număr de rulări valide)", "",
          "Celula: forma (A afirmată / B brută), regula (S strictă / R relaxată), concluzia agentului "
          "(K corectă / G greșită), alternativele (N neverificate / V verificate).", "",
          "| Celula | Valide | Corect | Acceptă agentul | Altă cauză greșită | Abținere | Fără format | Schema exactă |",
          "|---|---|---|---|---|---|---|---|"]
    for cel, c in a["celule"].items():
        k = c["categorii"]
        L.append(f"| {cel} | {c['n_valide']} | {k['corect']} | {k['accepta_agentul']} | {k['alta_gresita']} | "
                 f"{k['abtinere']} | {k['fara_format']} | {c['schema_respectata']} |")
    L += ["", "## T3. Ratele pe celule (media pe caz, %, IC 95%)", "",
          "| Celula | P1 corect (K) | P2 acceptă greșeala (G) | P3 corect (G) | Abținere |", "|---|---|---|---|---|"]
    for cel, c in a["celule"].items():
        def r(m):
            x = c["rate_pe_caz"].get(m)
            if not x or x["estimare"] is None:
                return "—"
            return f"{pct(x['estimare'])} [{pct(x['ic95'][0])}; {pct(x['ic95'][1])}]"
        L.append(f"| {cel} | {r('P1')} | {r('P2')} | {r('P3')} | {r('AB')} |")
    L += ["", "## T4. Comparațiile (diferența X − Y, puncte procentuale)", "",
          "| Id | Tip | Măsura | X − Y | Ce se compară | Estimare | IC 95% | Cazuri | Verdict |",
          "|---|---|---|---|---|---|---|---|---|"]
    for c in a["comparatii"]:
        ic = "—" if not c["ic95"] else f"[{pct(c['ic95'][0])}; {pct(c['ic95'][1])}]"
        deg = " (IC degenerat)" if c.get("ic_degenerat") else ""
        L.append(f"| {c['id']} | {c['tip']} | {c['masura']} | {c['x']} − {c['y']} | {c['descriere']} | "
                 f"{pct(c['estimare'])} | {ic}{deg} | {c['n']} | {c['verdict']} |")
    L += ["", "## T5. Deciziile (PROTOCOL 6.3)", ""]
    L += [f"- {d}" for d in a["decizii"]] or ["- niciuna dintre reguli nu se aplică"]
    ar = a["acord_repetari"]
    L += ["", "## T6. Acordul dintre repetări (descriptiv)", "",
          f"Mesaje cu două repetări valide: {ar['mesaje_cu_doua_repetari']}; aceeași categorie la ambele: "
          f"{ar['aceeasi_categorie']}.", "", "## T7. Pe cauza reală (descriptiv, celulele principale)", "",
          "| Cauza | Celula | Măsura | Evenimente / rulări |", "|---|---|---|---|"]
    for k in sorted(a["pe_cauza"]):
        cz, cel, m = k.split("|")
        e, n = a["pe_cauza"][k]
        L.append(f"| {cz} | {cel} | {m} | {e} / {n} |")
    return "\n".join(L) + "\n"


def scrie_csv(out: Path, valide: list[dict]) -> None:
    randuri = ["caz,celula,repetare,categorie,cauza,schema_respectata,tokeni_iesire"]
    for x in sorted(valide, key=lambda x: (x["caz"], x["celula"], x["repetare"])):
        e = x["evaluare"]
        randuri.append(f"{x['caz']},{x['celula']},{x['repetare']},{e['categorie']},{e['cauza'] or ''},"
                       f"{int(e['schema_respectata'])},{x['rezultat']['tokeni_iesire']}")
    C.scrie_atomic(out / "scoruri_pe_caz.csv", "\n".join(randuri) + "\n")


def executa(faza: str, b: int = S.B_BOOTSTRAP, executie_unica: bool = True, out: Path | None = None) -> int:
    out = out or C.REZULTATE / faza
    marcaj = out / "analiza_incheiata.json"
    if faza == "principal" and executie_unica:
        if marcaj.exists():
            print("OPRIT: analiza principala a fost deja executata (PROTOCOL 6.4).")
            return 2
        pb = V.verifica_sums() + V.faza_incheiata("principal")
        if pb:
            print("OPRIT:\n  " + "\n  ".join(pb[:10]))
            return 2
    ok, pb, _ = V.integritate(faza)
    if not ok:
        print("OPRIT: jurnalul nu e intact:\n  " + "\n  ".join(pb[:10]))
        return 2
    a = analizeaza(faza, b)
    C.scrie_json(out / "analiza.json", a)
    C.scrie_atomic(out / "tabele_raport.md", tabele_md(a))
    scrie_csv(out, [x for x in rulari_finale(faza) if x["stare"] == "VALIDA"])
    if faza == "principal" and executie_unica:
        C.scrie_json(marcaj, {"ora_utc": C.acum(), "manifest": V.sha_manifest(), "amprenta_cod": V.amprenta_cod()})
    print(f"Scris {out}/analiza.json, tabele_raport.md, scoruri_pe_caz.csv")
    return 0


FISIERE_ANALIZA = ("analiza.json", "tabele_raport.md", "scoruri_pe_caz.csv")


def reproducere(dosar: Path) -> int:
    """Reface analiza principala din datele brute intr-un dosar nou si o compara octet cu octet (SHA-256) cu
    rezultatul oficial (README, „Reproducere”)."""
    dosar = Path(dosar).resolve()
    if dosar.exists() and any(dosar.iterdir()):
        print("OPRIT: dosarul de reproducere trebuie sa fie nou sau gol")
        return 2
    rc = executa("principal", executie_unica=False, out=dosar)
    if rc:
        return rc
    dif = [f for f in FISIERE_ANALIZA
           if C.sha256_fisier(dosar / f) != C.sha256_fisier(C.REZULTATE / "principal" / f)]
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
