# Loja online no Railway — plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** a loja FastAPI roda no Railway com painel online e dados persistentes.

**Architecture:** imagem Docker com uv; disco em `/data`; uma flag desliga o botão de publicar no GitHub Pages em produção.

**Tech Stack:** Python 3.12, FastAPI, SQLite, uv, Docker, Railway.

**Spec:** `docs/superpowers/specs/2026-12-06-loja-online-design.md`

## Global Constraints
- `LOJA_DADOS=/data` em produção; nada de dados dentro da imagem.
- Porta vem de `$PORT`; uvicorn com `--proxy-headers --forwarded-allow-ips '*'`.
- `PUBLICAR_PAGES` padrão `"1"`; produção `"0"`.
- Nenhuma senha em arquivo versionado.

## Review Focus
- `PUBLICAR_PAGES=0`: POST `/admin/publicar` logado → 404, e o botão não aparece (teste na Task 1).
- Imagem não leva `dados/`, `.venv/`, `site/` (`.dockerignore`, conferido no build da Task 2).
- Primeiro start com `/data` vazio cria catálogo e fotos (verificado rodando o container na Task 2).
- Reinício do container mantém peças editadas (verificado com volume na Task 2).
- Links absolutos usam `https` atrás do proxy (`--proxy-headers`).

---

### Task 1: Flag PUBLICAR_PAGES

**Files:** Modify `app/config.py`, `app/rotas_admin.py`, `app/web.py`, `app/templates/admin/base.html`, `app/templates/admin/painel.html`; Test `tests/test_publicar.py`

**Interfaces:** Produces `config.PUBLICAR_PAGES: bool`; template var `publicar_pages`.

- [ ] Teste `test_publicar_desligado_some_do_painel`: com `monkeypatch.setattr(config, "PUBLICAR_PAGES", False)`, `/admin` não contém `action="/admin/publicar"` e o POST responde 404.
- [ ] Rodar: falha.
- [ ] Implementar a flag (`os.environ.get("PUBLICAR_PAGES", "1") == "1"`), passar para os templates e checar na rota.
- [ ] `uv run pytest -q` passa. Commit.

### Task 2: Imagem Docker e guia

**Files:** Create `Dockerfile`, `.dockerignore`, `DEPLOY.md`; Modify `README.md`

- [ ] Dockerfile: `python:3.12-slim`, uv copiado de `ghcr.io/astral-sh/uv`, `uv sync --frozen --no-dev`, `ENV LOJA_DADOS=/data PUBLICAR_PAGES=0`, CMD uvicorn conforme as restrições.
- [ ] `docker build` passa; `docker run` com volume e `PORT=8080` responde 200 em `/` e `/catalogo`, fotos em `/media/...` respondem 200; reiniciar o container mantém o banco.
- [ ] `DEPLOY.md`: criar conta, New Project → Deploy from GitHub repo, adicionar Volume em `/data`, variáveis, gerar domínio, primeiro acesso ao painel, domínio próprio.
- [ ] Commit.
