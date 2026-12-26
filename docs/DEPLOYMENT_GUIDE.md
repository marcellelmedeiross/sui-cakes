# Guia de publicação

## Como o site é publicado
Cada `git push` na `main` publica em produção na Vercel (projeto `sui-cakes`, time `mavnir-os`). Outras branches geram só um preview.

## Antes de publicar a branch `auditoria-producao`
1. Preencher os itens de `OWNER_PENDING_ITEMS.md` nas páginas `privacidade.html` e `condicoes.html` (ou decidir publicar com as páginas fora do rodapé até lá).
2. Reativar o Supabase e confirmar com um pedido de teste que a linha aparece em `public.pedidos`.
3. Rodar `python3 tools/csp.py` e `python3 tests/e2e.py`: tudo APROVADO.
4. Abrir o preview no iPhone e no Android: capa, cardápio, um pedido completo até abrir o WhatsApp.
5. Fazer o merge na `main` (pull request) — isso publica.

## Voltar atrás
Na Vercel, em Deployments, escolher o deploy anterior (`a855a46`) e usar “Promote to Production”. Ou `git revert` do merge.

## Ao mudar o JavaScript
Rode `python3 tools/csp.py` antes do commit. Sem isso, a CSP bloqueia o script e o site para de funcionar.

## Supabase gratuito
O plano gratuito pausa o projeto após cerca de 7 dias sem uso. Opções: plano pago, ou um acesso periódico agendado. Decisão da proprietária.
