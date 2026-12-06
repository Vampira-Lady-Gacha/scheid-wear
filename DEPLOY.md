# Colocar a loja no ar (Railway)

A loja roda no Railway, plano Hobby (cerca de US$ 5 por mês). Cada mudança enviada para a branch `main` no GitHub vai para o ar sozinha. O banco e as fotos ficam num disco do Railway e não se perdem nas atualizações.

**Antes de começar:** o `Dockerfile` precisa estar na branch `main` do GitHub. Sem ele, o Railway monta a loja sem o disco e sem as configurações certas.

## 1. Criar o projeto (uma vez, ~10 minutos)

1. Entre em https://railway.com e clique em **Login** → **GitHub**. Use a conta que tem o repositório `scheid-wear`.
2. Assine o plano **Hobby** em *Account → Plans*. O cartão é cadastrado por você.
3. Clique em **New Project** → **Deploy from GitHub repo** → escolha `scheid-wear`. Se ele não aparecer, clique em *Configure GitHub App* e libere o repositório.
4. O Railway acha o `Dockerfile` sozinho e começa a montar. Deixe terminar.

## 2. Disco para banco e fotos

No quadro do projeto, clique com o botão direito no serviço → **Attach Volume**:
- **Mount path:** `/data`

Sem isso, cada atualização apagaria peças, fotos e pedidos.

## 3. Variáveis

No serviço → aba **Variables** → **New Variable**:

| Nome | Valor |
|------|-------|
| `ADMIN_EMAIL` | o e-mail da sua irmã (vira o login do painel) |
| `ADMIN_SENHA` | uma senha inicial; ela troca depois em `/admin/conta` |
| `URL_PUBLICA` | o endereço da loja, ex.: `https://scheid.com.br` (por enquanto, o do passo 4) |

`LOJA_DADOS=/data`, `COOKIE_SEGURO=1` e `PUBLICAR_PAGES=0` já vêm prontos no Dockerfile.

## 4. Endereço

Serviço → **Settings** → **Networking** → **Generate Domain**. O Railway dá um endereço do tipo `scheid-wear-production.up.railway.app`. Coloque-o em `URL_PUBLICA` (passo 3) até ter o domínio próprio.

## 5. Primeiro acesso

1. Abra o endereço: as 5 camisetas do DROP 001 aparecem sozinhas.
2. Abra `/admin`, entre com `ADMIN_EMAIL` e `ADMIN_SENHA`, e troque a senha em **Minha senha**.
3. Em **Loja**: confira WhatsApp, cadastre a **chave Pix**, nome e cidade do recebedor. A partir daí o checkout mostra QR Code com o código do pedido.
4. Em **Peças**: preço, estoque, medidas e cuidados reais. Clique em **Já revisei** na visão geral.

Pelo celular é o mesmo endereço `/admin`. Dá para salvar na tela inicial.

## 6. Domínio próprio

1. Registre o domínio no https://registro.br (ex.: `scheid.com.br`).
2. No Railway: **Settings → Networking → Custom Domain** → digite `www.scheid.com.br`. Ele mostra um registro **CNAME**.
3. No registro.br: **DNS → Editar zona** → crie o CNAME `www` com o valor que o Railway mostrou.
4. Para o endereço sem `www` funcionar também, a forma mais simples é usar o DNS gratuito da Cloudflare (aceita CNAME na raiz). Peça ajuda nessa parte.
5. Troque `URL_PUBLICA` para `https://www.scheid.com.br`.

## Backup

Por enquanto, de vez em quando: serviço → **Volume** → **Backups** (se o plano oferecer) ou peça uma cópia do `loja.db`. Automatizar isso é o próximo passo.
