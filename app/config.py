"""Configuração lida do ambiente (com padrões para desenvolvimento)."""

import os
import secrets
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_DADOS = Path(os.environ.get("LOJA_DADOS", RAIZ / "dados"))
PASTA_UPLOADS = PASTA_DADOS / "uploads"

DATABASE_URL = os.environ.get("DATABASE_URL", f"sqlite:///{(PASTA_DADOS / 'loja.db').as_posix()}")


def _chave_secreta() -> str:
    """Usa SECRET_KEY do ambiente; sem ela, guarda uma chave gerada em dados/."""
    if chave := os.environ.get("SECRET_KEY"):
        return chave
    arquivo = PASTA_DADOS / ".secret_key"
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)
    if not arquivo.exists():
        arquivo.write_text(secrets.token_urlsafe(48), encoding="utf-8")
    return arquivo.read_text(encoding="utf-8").strip()


SECRET_KEY = _chave_secreta()
COOKIE_SEGURO = os.environ.get("COOKIE_SEGURO", "0") == "1"
URL_PUBLICA = os.environ.get("URL_PUBLICA", "").rstrip("/")

# Versão estática (GitHub Pages): sem servidor, a sacola fecha o pedido pelo WhatsApp.
ESTATICO = os.environ.get("LOJA_ESTATICO", "0") == "1"
BASE = os.environ.get("LOJA_BASE", "").rstrip("/")

# Botão "Publicar no site" (gera o GitHub Pages). Desligado no servidor online,
# onde as mudanças do painel já valem na hora.
PUBLICAR_PAGES = os.environ.get("PUBLICAR_PAGES", "1") == "1"

# Atrás de um proxy (Railway): o IP do visitante vem do X-Forwarded-For.
ATRAS_DE_PROXY = os.environ.get("ATRAS_DE_PROXY", "0") == "1"

TAMANHO_MAX_FOTO = 8 * 1024 * 1024
LADO_MAX_FOTO = 1400
