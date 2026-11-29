#!/usr/bin/env python3
"""Reconstitui o ZIP histórico de 15 partes de até 20 MB."""
import hashlib
import shutil
import sys
import tempfile
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "acervo-partes"
OUTPUT = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ROOT.parent / "Eldoria-Codex-Historico.zip"
EXPECTED = "a6487b7cc0aeca316934adfd2da0fe0940dd66a4371d660c183831f399a5f8e3"
parts = [SOURCE / f"Eldoria.zip.part{i:02d}" for i in range(1, 16)]
for i, part in enumerate(parts):
    size = 20000000 if i < 14 else 16558939
    if not part.is_file() or part.stat().st_size != size:
        raise SystemExit(f"Parte ausente ou tamanho incorreto: {part.name}")
if OUTPUT.exists():
    raise SystemExit(f"Destino já existe: {OUTPUT}")
temp = OUTPUT.with_suffix(".tmp")
if temp.exists():
    raise SystemExit(f"Temporário já existe: {temp}")
try:
    h = hashlib.sha256()
    with temp.open("xb") as out:
        for part in parts:
            with part.open("rb") as f:
                for chunk in iter(lambda: f.read(1024*1024), b""):
                    h.update(chunk)
                    out.write(chunk)
    if h.hexdigest() != EXPECTED:
        raise SystemExit("SHA-256 divergente.")
    with zipfile.ZipFile(temp) as z:
        if z.testzip() is not None:
            raise SystemExit("ZIP corrompido.")
    temp.rename(OUTPUT)
    print(f"ZIP original validado: {OUTPUT}")
finally:
    if temp.exists():
        temp.unlink()
