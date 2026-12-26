# Guia de publicação

## Como o site é publicado
Cada `git push` na `main` publica em produção na Vercel (projeto `sui-cakes`, time `mavnir-os`). Outras branches geram só um preview.

## Antes de publicar a branch `auditoria-producao`
1. Conferir os itens em aberto de `OWNER_PENDING_ITEMS.md`.
2. Rodar `python3 tools/csp.py` e `python3 tests/e2e.py`: tudo APROVADO.
3. Abrir o preview no iPhone e no Android: capa, cardápio, um pedido completo até abrir o WhatsApp.
4. Fazer o merge na `main` (pull request) — isso publica.

## Voltar atrás
Na Vercel, em Deployments, escolher o deploy anterior (`a855a46`) e usar “Promote to Production”. Ou `git revert` do merge.

## Ao mudar o JavaScript
Rode `python3 tools/csp.py` antes do commit. Sem isso, a CSP bloqueia o script e o site para de funcionar.

## Supabase
O site não usa mais o Supabase. O projeto “sui-cakes” continua pausado na conta e pode ser apagado pela proprietária, se quiser.
