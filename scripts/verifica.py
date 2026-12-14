"""Integritatea: manifestul SHA256SUMS (L09), jurnalele (L18) si concordanta lor cu planurile si cu oracolul.

python scripts/verifica.py [pilot|minipilot|principal]

Fisierele inghetate: protocolul, toate scripturile .py, cazurile si planurile. La fiecare rulare se verifica: rularea
e in plan, cererea trimisa are amprenta planificata, secventa incercarilor e permisa (1 VALIDA; 1 INVALIDA; 1 INVALIDA
+ 2 VALIDA; 1 INVALIDA + 2 INVALIDA), sesiunea are linie de pornire, iar evaluarea salvata se recalculeaza din
raspuns cu oracolul curent si coincide.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import oracol  # noqa: E402

CONFIG_CERERE = ("consilier", "max_tokens", "parametri", "preturi")
SECVENTE = ([(1, "VALIDA")], [(1, "INVALIDA")], [(1, "INVALIDA"), (2, "VALIDA")], [(1, "INVALIDA"), (2, "INVALIDA")])
CAMPURI = {"id_rulare": str, "faza": str, "caz": str, "celula": str, "repetare": int, "incercare": int,
           "stare": str, "sesiune": str, "ora_utc": str, "sha256_prompt": str}


def fisiere_inghetate() -> list[Path]:
    fis = [C.ROOT / "PROTOCOL.md"] + sorted(C.SCRIPTS.glob("*.py"))
    fis += [C.DATA / n for n in ("cazuri.json", "cazuri_pilot.json")] + [C.cale_plan(f, generator=True) for f in C.FAZE]
    arh = C.dosar_arhiva_pilot()
    fis += [arh / n for n in ("cazuri_pilot.json", "plan_pilot.json") if (arh / n).exists()]
    return fis


def versiuni() -> dict[str, str]:
    return {p.relative_to(C.ROOT).as_posix(): (C.sha256_fisier(p) if p.exists() else "LIPSA")
            for p in fisiere_inghetate()}


def amprenta_cod() -> str:
    """Pachetul curent plus testele si scheletul raportului (intrarile repetitiei generale), fara randul „Stare:” al
    protocolului, care se schimba la inghetare (L24)."""
    v = versiuni()
    for p in sorted((C.ROOT / "teste").glob("*.py")) + [C.ROOT / "raport" / "schelet_raport.md"]:
        v[p.relative_to(C.ROOT).as_posix()] = C.sha256_fisier(p) if p.exists() else "LIPSA"
    prot = C.ROOT / "PROTOCOL.md"
    if prot.exists():
        text = "\n".join(r for r in prot.read_text(encoding="utf-8").splitlines() if not r.startswith("**Stare:**"))
        v["PROTOCOL.md"] = C.sha256_text(text)
    return C.sha256_text(json.dumps(v, sort_keys=True))


def text_manifest() -> str:
    return "".join(f"{h}  {rel}\n" for rel, h in versiuni().items())


def sha_manifest() -> str | None:
    return C.sha256_fisier(C.SUMS) if C.SUMS.exists() else None


def verifica_sums() -> list[str]:
    if not C.SUMS.exists():
        return ["SHA256SUMS lipseste (experimentul nu este inghetat)"]
    asteptat = {}
    for linie in C.SUMS.read_text(encoding="utf-8").splitlines():
        if linie.strip():
            h, rel = linie.split("  ", 1)
            asteptat[rel] = h
    actual = versiuni()
    pb = [f"{rel}: {'lipseste' if h == 'LIPSA' else 'difera de versiunea inghetata'}"
          for rel, h in actual.items() if rel in asteptat and h != asteptat[rel]]
    pb += [f"{rel}: nu este in SHA256SUMS" for rel in actual if rel not in asteptat]
    pb += [f"{rel}: listat in SHA256SUMS, dar nu mai face parte din pachet" for rel in asteptat if rel not in actual]
    return pb


def integritate(faza: str, strict_evaluare: bool | None = None) -> tuple[bool, list[str], dict]:
    """Verifica jurnalul fazei fata de plan. Intoarce (ok, probleme, rezumat). Evaluarea salvata se compara cu
    oracolul curent mereu in faza principala; in pilot si mini-pilot doar la cerere, pentru ca o corectura a
    oracolului dupa pilot (PROTOCOL 7.4) schimba evaluarile vechi (analiza le recalculeaza oricum, mai jos)."""
    if strict_evaluare is None:
        strict_evaluare = faza == "principal"
    pb = []
    try:
        rulari = C.citeste_jsonl(C.cale_rulari(faza))
        sesiuni = C.citeste_jsonl(C.cale_sesiuni())
    except ValueError as e:
        return False, [str(e)], {}
    if not C.cale_plan(faza).exists():
        return False, ["lipseste planul fazei"], {}
    plan = {x["id_rulare"]: x for x in C.citeste_json(C.cale_plan(faza))["rulari"]}
    cazuri = C.incarca_cazuri(faza)
    porniri = [s for s in sesiuni if s.get("tip") == "pornire" and s.get("faza") == faza]
    pornite = {s["sesiune"] for s in porniri}
    # Codex I3: aceeasi configuratie a cererii in toate sesiunile fazei (modelul, limita, parametrii, preturile).
    config = {json.dumps({k: s.get(k) for k in CONFIG_CERERE}, sort_keys=True) for s in porniri}
    if len(config) > 1:
        pb.append(f"sesiunile fazei {faza} au configuratii diferite ale cererii: {sorted(config)}")
    # Codex B4: fiecare incercare din jurnal are transmisia ei in registrul costurilor.
    try:
        trimise = {a.get("id_rulare") for a in C.citeste_jsonl(C.cale_apeluri_api()) if a.get("tip") == "trimis"}
    except ValueError as e:
        return False, [f"registrul costurilor: {e}"], {}
    pe_rulare: dict[str, list] = {}
    for x in rulari:
        for k, t in CAMPURI.items():
            if not isinstance(x.get(k), t):
                pb.append(f"{x.get('id_rulare')}: campul {k} lipseste sau are alt tip")
        if x.get("faza") != faza:
            pb.append(f"{x.get('id_rulare')}: faza {x.get('faza')!r} in jurnalul fazei {faza}")
        p = plan.get(x.get("id_rulare"))
        if p is None:
            pb.append(f"{x.get('id_rulare')}: nu este in plan")
            continue
        for k in ("caz", "celula", "repetare", "sha256_prompt"):
            if x.get(k) != p[k]:
                pb.append(f"{x['id_rulare']}: {k} difera de plan")
        if x.get("sesiune") not in pornite:
            pb.append(f"{x['id_rulare']}: sesiunea {x.get('sesiune')} nu are linie de pornire")
        if f"{x['id_rulare']}#i{x.get('incercare')}" not in trimise:
            pb.append(f"{x['id_rulare']}: incercarea {x.get('incercare')} lipseste din registrul costurilor")
        if x.get("stare") == "VALIDA":
            if not isinstance(x.get("rezultat"), dict) or not isinstance(x.get("evaluare"), dict):
                pb.append(f"{x['id_rulare']}: rulare valida fara rezultat sau evaluare")
                continue
            ev = oracol.evalueaza(x["rezultat"]["raspuns"], cazuri[x["caz"]], x["celula"])
            if ev != x["evaluare"] and strict_evaluare:
                pb.append(f"{x['id_rulare']}: evaluarea salvata difera de oracolul curent")
        elif x.get("stare") != "INVALIDA":
            pb.append(f"{x['id_rulare']}: stare necunoscuta {x.get('stare')!r}")
        pe_rulare.setdefault(x["id_rulare"], []).append((x.get("incercare"), x.get("stare")))
    for rid, secv in pe_rulare.items():
        if secv not in SECVENTE:
            pb.append(f"{rid}: secventa de incercari nepermisa {secv}")
    finale = {rid: secv[-1][1] for rid, secv in pe_rulare.items()
              if secv in SECVENTE and (secv[-1][1] == "VALIDA" or len(secv) == 2)}
    rez = {"planificate": len(plan), "cu_rezultat_final": len(finale),
           "valide": sum(v == "VALIDA" for v in finale.values()),
           "invalide_definitiv": sum(v == "INVALIDA" for v in finale.values()),
           "in_asteptare": len(plan) - len(finale)}
    return not pb, pb, rez


def faza_incheiata(faza: str) -> list[str]:
    """Lista problemelor care impiedica declararea fazei incheiate (gol = incheiata)."""
    ok, pb, rez = integritate(faza)
    if not ok:
        return pb[:10]
    if rez["in_asteptare"]:
        return [f"{rez['in_asteptare']} rulari fara rezultat final"]
    return []


def main() -> int:
    faze = sys.argv[1:] or [f for f in C.FAZE if C.cale_rulari(f).exists()]
    rc = 0
    sums = verifica_sums()
    print("SHA256SUMS: " + ("OK" if not sums else "; ".join(sums[:5])))
    if C.SUMS.exists() and sums:                 # Codex M1: pachetul inghetat cu manifest gresit = eroare
        rc = 1
    for f in faze:
        ok, pb, rez = integritate(f)
        print(f"{f}: {'OK' if ok else 'PROBLEME'} {rez}")
        for p in pb[:20]:
            print("  " + p)
        rc |= not ok
    return rc


if __name__ == "__main__":
    sys.exit(main())
