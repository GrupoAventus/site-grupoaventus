# Site do Grupo Aventus (grupoaventus.com.br)

Página única, estática. Hospedada no Railway: cada push na `main` publica sozinho.

## Como editar
1. Edite o texto/estilo em `src/template.html`.
2. Rode `python3 build.py` — ele gera `public/index.html` (ícones, logo do lobo e lista de clientes entram aqui).
3. Faça commit e push. O Railway publica em ~1 minuto.

## WhatsApp
Em `src/template.html`, procure `var WHATSAPP = ''` e coloque o número com DDI (ex.: `'5541999999999'`).
Com o número preenchido, "Fale com um especialista" abre o WhatsApp direto. Vazio, abre o formulário.

## Formulário
Os contatos vão para o Apps Script do AventusCS (ação `siteLead`) e aparecem no **Centro de operações**.

## Domínio
O site de verdade (Railway) fica em **www.grupoaventus.com.br**. O domínio sem `www`
(`grupoaventus.com.br`) não pode apontar direto para o Railway — o padrão de DNS não permite
CNAME no domínio raiz, e o Registro.br não tem o recurso (ALIAS/ANAME) que resolveria isso sem
precisar trocar de provedor de DNS. Por isso o domínio raiz é servido pelo **GitHub Pages**
(pasta `docs/` deste repositório, habilitada em Settings → Pages), que só redireciona para
`www.grupoaventus.com.br`.

Registros a criar no Registro.br (Configurar endereçamento → Modo avançado → Configurar zona DNS):
- `A` `@` → `185.199.108.153`
- `A` `@` → `185.199.109.153`
- `A` `@` → `185.199.110.153`
- `A` `@` → `185.199.111.153`
- `CNAME` `www` → (endereço que o Railway mostrar em Settings → Networking → Custom Domain)
- `TXT` `_railway-verify.www` → (valor que o Railway mostrar)

Não mexa no CNAME `clientes` (é o AventusCS).
