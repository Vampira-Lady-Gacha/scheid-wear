# Loja SCHEID para rodar online (Railway). Banco e fotos ficam no disco montado em /data.
FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.9.5 /uv /bin/uv

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app
COPY static ./static

ENV PATH="/app/.venv/bin:$PATH" \
    LOJA_DADOS=/data \
    PUBLICAR_PAGES=0 \
    COOKIE_SEGURO=1 \
    ATRAS_DE_PROXY=1 \
    PORT=8080

EXPOSE 8080
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT} --proxy-headers --forwarded-allow-ips '*'"]
