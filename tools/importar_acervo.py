#!/usr/bin/env python3
"""Importa o pacote original de Eldoria sem alterar o Git nem fazer push."""
import hashlib
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

EXPECTED_SHA256 = "a6487b7cc0aeca316934adfd2da0fe0940dd66a4371d660c183831f399a5f8e3"
ROOT = Path(__file__).resolve().parents[1]

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(f.read()).hexdigest()

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python tools/importar_acervo.py /caminho/Eldoria-Codex-Historico.zip")
    archive = Path(sys.argv[1]).expanduser().resolve()
    if digest(archive) != EXPECTED_SHA256:
        raise SystemExit("SHA-256 divergente. Não foi importado nenhum arquivo.")
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise SystemExit("ZIP corrompido.")
        source = Path(tmp) / "Eldoria-Codex"
        for item in z.infolist():
            p = PurePosixPath(item.filename)
            if p.is_absolute() or ".." in p.parts or not p.parts or p.parts[0] != "Eldoria-Codex":
                raise SystemExit("Caminho inesperado no ZIP.")
        z.extractall(tmp)
        required = ["index.html", "AGENTS.md", "docs/ROTEIRO-CANONICO.md", "historico/catalogo.html", "historico/inventario.json"]
        if not all((source / p).is_file() for p in required):
            raise SystemExit("Estrutura incompleta.")
        counts = [sum(p.is_file() for p in (source / d).iterdir()) for d in ["assets/manga", "historico/imagens", "historico/versoes"]]
        if counts != [48, 207, 53]:
            raise SystemExit(f"Contagens inesperadas: {counts}")
        files = [p for p in source.rglob("*") if p.is_file()]
        # As orientações atualizadas no GitHub prevalecem; preservar as cópias do ZIP.
        authoritative = {"AGENTS.md", "docs/ROTEIRO-CANONICO.md"}
        planned = []
        for p in files:
            rel = p.relative_to(source)
            dest = ROOT / rel
            if str(rel) in authoritative and dest.is_file() and digest(dest) != digest(p):
                dest = ROOT / "historico" / "documentos-originais" / rel
            if dest.exists() and (not dest.is_file() or digest(dest) != digest(p)):
                raise SystemExit(f"Conflito: {dest.relative_to(ROOT)}. Nenhum arquivo foi copiado.")
            planned.append((p, dest))
        for p, dest in planned:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                shutil.copy2(p, dest)
        for p, dest in planned:
            if digest(p) != digest(dest):
                raise SystemExit(f"Falha na conferência: {p.name}")
        print(f"Importados e conferidos {len(files)} arquivos; 48 imagens da base, 207 históricas e 53 versões.")
        print("Execute python tools/verificar.py, revise git status, atualize MIGRACAO.md e faça commit/push.")
if __name__ == "__main__":
    main()
