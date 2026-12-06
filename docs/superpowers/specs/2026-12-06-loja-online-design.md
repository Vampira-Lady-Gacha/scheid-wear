# Loja inteira online (Railway) — desenho

**Por quê:** a irmã (dona da marca) precisa editar peças, fotos, preço, estoque e pedidos sozinha, pelo celular. O painel só existia no PC do Victor e o site no ar (GitHub Pages) era estático.

**Objetivo:** a loja FastAPI que já existe roda num servidor público; painel em `/admin` acessível de qualquer lugar; mudanças valem na hora; Pix com código do pedido e estoque real passam a funcionar.

**Fora do escopo:** backup automático do banco (depois), multi-usuário além do admin atual, troca de stack.

**Anti-objetivo:** perder banco ou fotos a cada atualização do código; expor o painel sem cookie seguro.

## Abordagens consideradas
- **Loja inteira no Railway (escolhida):** ~US$ 5/mês, deploy automático da `main`, disco persistente para SQLite e fotos. Quase sem código novo.
- Refazer sobre Supabase: grátis, mas reescrever painel e pedidos; projeto dorme sem uso.
- Fly.io / Render: Fly exige mais configuração; Render cobra mais pelo disco.

## Decisões
- Imagem Docker com `uv`; `uvicorn app.main:app --host 0.0.0.0 --port $PORT --proxy-headers --forwarded-allow-ips '*'`.
- Disco do Railway montado em `/data`; `LOJA_DADOS=/data`.
- Variáveis: `SECRET_KEY`, `COOKIE_SEGURO=1`, `URL_PUBLICA`, `ADMIN_EMAIL` (e-mail da irmã), `ADMIN_SENHA` (digitada por eles no Railway), `PUBLICAR_PAGES=0`.
- Com `PUBLICAR_PAGES=0` o botão "Publicar no site" some e `/admin/publicar` responde 404. Padrão `1` (no PC continua funcionando).
- Sem migração de dados: o servidor cria o catálogo do DROP 001 sozinho no primeiro start (seed já copia as fotos).
- Guia `DEPLOY.md` com o passo a passo de clique (conta, repositório, disco, variáveis, domínio).
- Depois de no ar: domínio próprio apontado ao Railway; GitHub Pages vira redirecionamento.

## Para o construtor
Nome exato dos arquivos de deploy e o texto do guia.
