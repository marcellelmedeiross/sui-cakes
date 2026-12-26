# Changelog

## auditoria-producao (26/12/2026) — em revisão, não publicado
### Segurança
- CSP com hash, Permissions-Policy, X-Frame-Options DENY, COOP.
- `cleanState()` valida o rascunho salvo; limites de tamanho; data máxima de 1 ano; caracteres de controle removidos da mensagem.
- `tools/csp.py` recalcula a CSP.
### Pedido
- Valor marcado como estimativa sujeita à confirmação (mensagem, tela final, condições).
- Tela final: aviso de que o pedido só fica confirmado após resposta da Sueli e botão “Copiar o pedido”.
### Desempenho
- Fontes locais, WebP, cardápio por aba, preload do pôster da capa.
### SEO
- Título, descrição, canonical, Open Graph (`og.jpg` com fotos reais da Sui Cakes), JSON-LD `Bakery` sem endereço nem horário inventados, `robots.txt`, `sitemap.xml`.
### Páginas
- `/privacidade`, `/condicoes` (com marcações [PENDENTE], `noindex`), `404.html`; links no rodapé.
### Testes e docs
- `tests/e2e.py`, `tests/server.py`, `docs/`.

## main a855a46 (25/12/2026) — produção atual
Cardápio sem efeito de vidro, ilustrações refinadas, massa branca no bentô.
