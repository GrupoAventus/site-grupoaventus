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
No Railway: serviço → Settings → Networking → Custom Domain. Depois crie no Registro.br os registros que o Railway mostrar.
Não mexa no CNAME `clientes` (é o AventusCS).
