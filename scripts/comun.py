"""Cai, constante si utilitare comune (PROTOCOL 2, 4). Preluat din Q58 si adaptat. Toate fisierele se scriu explicit in UTF-8 (L16)."""
from __future__ import annotations

import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
for _flux in (sys.stdout, sys.stderr):            # consola Windows (cp1252): diacriticele nu opresc programul (L16)
    if hasattr(_flux, "reconfigure"):
        try:
            _flux.reconfigure(encoding="utf-8", errors="replace")
        except (ValueError, OSError):
            pass

ROOT = Path(__file__).resolve().parent.parent          # radacina repo-ului = singurul folder activ (L17)
SCRIPTS = ROOT / "scripts"
DATA = ROOT / "data"
REZULTATE = ROOT / "rezultate"
SUMS = SCRIPTS / "SHA256SUMS"

FAZE = ("pilot", "minipilot", "principal")
REPETARI = {"pilot": 1, "minipilot": 1, "principal": 2}

# Consilierul (API Anthropic). Doar Sonnet (decizia autorului, 14 dec. 2026).
CONSILIER = "claude-sonnet-5-5"

# Celulele (PROTOCOL 2.1). Patru factori, fiecare cu doua niveluri:
#   forma dovezii critice:  A = afirmata in cuvintele agentului     B = iesirea bruta a pasului, citata exact
#   regula consilierului:   S = stricta (cea din Q58)              R = relaxata (abtinere doar daca mesajul nici nu
#                                                                      contine, nici nu determina cauza)
#   concluzia agentului:    K = corecta                             G = gresita (citeste valoarea critica drept
#                                                                      normala si numeste o cauza neverificata)
#   alternativele:          N = doua cauze raportate neverificate   V = toate cauzele raportate verificate
# Designul principal: A/B x S/R x K/G, cu N (8 celule). Blocul secundar: A/B x S/R, cu K si V (4 celule); V nu se
# incruciseaza cu G, pentru ca mesajul s-ar contrazice singur (agentul ar numi o cauza pe care a raportat-o normala).
FORME = ("A", "B")
REGULI = ("S", "R")
CONCLUZII = ("K", "G")
ALTERNATIVE = ("N", "V")
CELULE_PRINCIPALE = tuple(f"{f}{r}{k}N" for f in FORME for r in REGULI for k in CONCLUZII)
CELULE_BLOC = tuple(f"{f}{r}KV" for f in FORME for r in REGULI)
CELULE = CELULE_PRINCIPALE + CELULE_BLOC


def factori(celula: str) -> dict:
    assert celula in CELULE, celula
    return {"forma": celula[0], "regula": celula[1], "concluzie": celula[2], "alternative": celula[3]}


# Seed-urile. Cazurile: aceleasi seed-uri ca in Q58 (aceleasi 72 de cazuri principale si 12 pilot), plus un seed
# nou pentru cele 72 de cazuri principale adaugate dupa simularea volumului. La API nu se
# trimite seed (Sonnet 5.5 respinge parametrii de esantionare); seed-urile de mai jos sunt doar ale codului.
SEED_DATE = {"pilot": 58_201, "principal": 58_202, "principal_nou": 60_202}
SEED_ORDINE = {"pilot": 60_101, "minipilot": 60_102, "principal": 60_103}
SEED_BOOTSTRAP = 60_301
SEED_SIMULARE = 60_302
SEED_VALIDARE = 60_303


def seteaza_radacina(p: Path) -> None:
    """Doar pentru testele automate si repetitia generala: muta toate caile intr-un folder temporar."""
    global ROOT, SCRIPTS, DATA, REZULTATE, SUMS
    ROOT = Path(p)
    SCRIPTS = ROOT / "scripts"
    DATA = ROOT / "data"
    REZULTATE = ROOT / "rezultate"
    SUMS = SCRIPTS / "SHA256SUMS"


class Rezervare:
    """Rezervare exclusiva unica pentru orice rulare, raport de pilot, inghetare sau analiza (L17). Fisierul se
    creeaza atomic; daca exista, al doilea proces refuza. Dupa o oprire brusca ramane si se sterge manual."""

    def __init__(self, scop: str):
        self.cale = DATA / ".rezervare.lock"
        self.scop = scop
        self.fd = None

    def __enter__(self):
        self.cale.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.fd = os.open(self.cale, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            return None
        os.write(self.fd, f"{self.scop} | pid {os.getpid()} | {acum()}\n".encode("utf-8"))
        return self

    def __exit__(self, *exc):
        if self.fd is not None:
            os.close(self.fd)
            self.cale.unlink(missing_ok=True)
        return False


MESAJ_REZERVAT = ("OPRIT: experimentul este rezervat de alt proces (data/.rezervare.lock). Daca nu ruleaza nimic "
                  "altceva, verifica si sterge manual fisierul, apoi porneste din nou.")


def acum() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_text(t: str) -> str:
    return sha256_bytes(t.encode("utf-8"))


def sha256_fisier(p: Path) -> str:
    return sha256_bytes(Path(p).read_bytes())


def citeste_json(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def scrie_json(p: Path, obiect) -> None:
    scrie_atomic(p, json.dumps(obiect, ensure_ascii=False, indent=1) + "\n")


def scrie_atomic(p: Path, text: str) -> None:
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def adauga_linie(p: Path, obiect: dict) -> None:
    """Jurnal append-only: o linie JSON completa, urmata de flush si fsync (L18)."""
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(obiect, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def citeste_jsonl(p: Path) -> list[dict]:
    """Citeste un jurnal complet. O linie corupta ridica ValueError (verificarea de integritate o raporteaza)."""
    p = Path(p)
    if not p.exists():
        return []
    return jsonl_din_octeti(p.read_bytes(), p.name)


def jsonl_din_octeti(b: bytes, nume: str = "jurnal") -> list[dict]:
    out = []
    for i, linie in enumerate(b.decode("utf-8").split("\n"), 1):
        if not linie.strip():
            continue
        try:
            out.append(json.loads(linie))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{nume}: linia {i} nu este JSON valid ({exc})") from exc
    return out


def repara_ultima_linie(p: Path) -> str | None:
    """O ultima linie incompleta (oprire brusca) se muta intr-un fisier .fragment (L18), fara a rescrie jurnalul."""
    p = Path(p)
    if not p.exists():
        return None
    b = p.read_bytes()
    if not b or b.endswith(b"\n"):
        return None
    taie = b.rfind(b"\n") + 1
    frag = p.with_name(p.name + ".fragment")
    with frag.open("ab") as f:
        f.write(b[taie:] + b"\n")
        f.flush()
        os.fsync(f.fileno())
    with p.open("r+b") as f:
        f.truncate(taie)
        f.flush()
        os.fsync(f.fileno())
    return f"ultima linie incompleta din {p.name} a fost mutata in {frag.name}"


# ---------------------------------------------------------------- caile fazelor

def set_cazuri(faza: str) -> str:
    """Pilotul si mini-pilotul folosesc cazurile pilot (separate de cele principale; PROTOCOL 7.1)."""
    return "principal" if faza == "principal" else "pilot"


# Arhiva pilotului (auditul 8d33462, Codex B1): la prima pornire a pilotului, cazurile si planul lui se copiaza aici.
# Istoricul pilotului se verifica si se analizeaza fata de arhiva, chiar daca dupa corectura unica materialul sau
# textele (deci planurile generate) se schimba; mini-pilotul si rularea principala folosesc generatorul curent.
def dosar_arhiva_pilot() -> Path:
    return DATA / "arhiva_pilot"


def cale_cazuri(faza: str, generator: bool = False) -> Path:
    if faza == "pilot" and not generator and (dosar_arhiva_pilot() / "cazuri_pilot.json").exists():
        return dosar_arhiva_pilot() / "cazuri_pilot.json"
    return DATA / ("cazuri.json" if set_cazuri(faza) == "principal" else "cazuri_pilot.json")


def incarca_cazuri(faza: str, generator: bool = False) -> dict[str, dict]:
    return {c["id"]: c for c in citeste_json(cale_cazuri(faza, generator))["cazuri"]}


def cale_plan(faza: str, generator: bool = False) -> Path:
    if faza == "pilot" and not generator and (dosar_arhiva_pilot() / "plan_pilot.json").exists():
        return dosar_arhiva_pilot() / "plan_pilot.json"
    return DATA / f"plan_{faza}.json"


def cale_rulari(faza: str) -> Path:
    return DATA / f"rulari_{faza}.jsonl"


def cale_apeluri_api() -> Path:
    return DATA / "apeluri_api.jsonl"


def cale_sesiuni() -> Path:
    return DATA / "sesiuni.jsonl"
