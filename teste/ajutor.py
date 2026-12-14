"""Utilitare comune testelor: un folder temporar cu copia repo-ului si consilierul simulat."""
from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADACINA / "scripts"))
sys.dont_write_bytecode = True

import comun as C  # noqa: E402

CHEIE = "sk-ant-cheie-de-test-pentru-testele-automate"


class FolderTemporar:
    """Copia minima a repo-ului intr-un folder gol; caile din `comun` se muta acolo pe durata testului."""

    def __enter__(self) -> Path:
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        shutil.copytree(RADACINA / "scripts", t / "scripts",
                        ignore=shutil.ignore_patterns("__pycache__", "SHA256SUMS"))
        (t / "data").mkdir()
        for f in ["cazuri.json", "cazuri_pilot.json"] + [f"plan_{x}.json" for x in C.FAZE]:
            shutil.copy2(RADACINA / "data" / f, t / "data" / f)
        shutil.copy2(RADACINA / "PROTOCOL.md", t / "PROTOCOL.md")
        C.seteaza_radacina(t)
        return t

    def __exit__(self, *exc):
        C.seteaza_radacina(RADACINA)
        self.tmp.cleanup()
        return False
