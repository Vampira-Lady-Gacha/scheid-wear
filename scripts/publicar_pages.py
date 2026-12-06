"""Gera o site estático a partir do painel e publica na branch gh-pages (GitHub Pages).

Passos: roda exportar_pages.py (peças, fotos e configurações do banco em dados/),
copia site/ para um worktree temporário da gh-pages, faz o commit e o push.
O GitHub Pages atualiza o site em um ou dois minutos.

Uso: uv run python scripts/publicar_pages.py
"""

import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "site"
BRANCH = "gh-pages"


class ErroPublicacao(Exception):
    pass


def _rodar(*comando: str, pasta: Path = RAIZ) -> str:
    resultado = subprocess.run(comando, cwd=pasta, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if resultado.returncode != 0:
        saida = (resultado.stderr or resultado.stdout).strip().splitlines()
        raise ErroPublicacao(f"Falhou: {' '.join(comando[:3])}… {saida[-1] if saida else ''}".strip())
    return resultado.stdout.strip()


def publicar() -> str:
    """Exporta e publica. Devolve uma frase curta dizendo o que aconteceu."""
    _rodar(sys.executable, str(RAIZ / "scripts" / "exportar_pages.py"))
    _rodar("git", "fetch", "-q", "origin", BRANCH)
    origem = _rodar("git", "rev-parse", "--short", "HEAD")

    pasta = Path(tempfile.mkdtemp(prefix="scheid-gh-pages-"))
    shutil.rmtree(pasta)
    _rodar("git", "worktree", "add", "-q", "-B", BRANCH, str(pasta), f"origin/{BRANCH}")
    try:
        _rodar("git", "rm", "-rq", "--ignore-unmatch", ".", pasta=pasta)
        shutil.copytree(SAIDA, pasta, dirs_exist_ok=True)
        _rodar("git", "add", "-A", pasta=pasta)
        if not _rodar("git", "status", "--porcelain", pasta=pasta):
            return "O site já estava igual ao painel. Nada para publicar."
        quando = datetime.now().strftime("%d/%m/%Y %H:%M")
        _rodar("git", "commit", "-q", "-m", f"Site publicado pelo painel em {quando} (código {origem})", pasta=pasta)
        _rodar("git", "push", "-q", "origin", BRANCH, pasta=pasta)
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(pasta)], cwd=RAIZ, capture_output=True)
    return "Site enviado. Em um ou dois minutos as mudanças aparecem no ar."


if __name__ == "__main__":
    try:
        print(publicar())
    except ErroPublicacao as erro:
        print(erro, file=sys.stderr)
        sys.exit(1)
