# Relatório de testes

Execução: 26/12/2026, Chrome headless (Playwright), servidor local `tests/server.py` que aplica os cabeçalhos do `vercel.json`. WhatsApp interceptado: nada real enviado.
Comando: `CHROME=/usr/bin/google-chrome AXE=…/axe.min.js python3 tests/e2e.py` · Resultado bruto: `tests/results.json`

**Resultado: 33 de 33 aprovados** (5ª rodada).

| ID | Teste | Status | Evidência |
|---|---|---|---|
| SEC-01 | Cabeçalho CSP presente | APROVADO | |
| SEC-02 | 0 violações de CSP (4 telas, 5 abas) | APROVADO | |
| QA-01 | Console sem erros | APROVADO | 0 erros |
| SEC-H-* | X-Frame-Options, Permissions-Policy, nosniff, Referrer-Policy, COOP | APROVADO | 5 cabeçalhos |
| FUN-01 | Black soma R$ 20 | APROVADO | bolo M: Black 370 · Baunilha 350 |
| FUN-09 | Cardápio: legenda de alergênicos e recheios marcados | APROVADO | nozes, Nutella (2), Oreo |
| FUN-10 | Maracujá & chocolate sem “massa black” | APROVADO | |
| FUN-11 | Mensagem com alergênicos; resumo com Pix/cartão/dinheiro, faixas de cancelamento e aceite da política | APROVADO | |
| FUN-12 | Página inicial com formas de pagamento e cancelamento por faixas | APROVADO | |
| UX-03 | Menu: Informações abre Condições de encomenda | APROVADO | |
| UX-04 | Menu desktop com as mesmas seções do celular (inclui Informações) | APROVADO | |
| PRIV-03 | Aviso de privacidade: aparece na 1ª visita, “Não guardar” não salva nada, reabre pelo rodapé, “Aceitar” salva | APROVADO | |
| FUN-02 | 5% só pelo botão “Começar com 5% OFF” | APROVADO | 351 com botão (cheio 370); sem botão, sem cupom |
| FUN-03 | Desconto some se começar por outro botão | APROVADO | |
| FUN-04 | Mensagem diz “sujeito à confirmação da Sueli” | APROVADO | |
| FUN-05 | Bentô sem Bem casado, com Massa branca | APROVADO | |
| FUN-06 | Data: bloqueia ontem e máximo+1, aceita mínimo e máximo | APROVADO | 29/12/2026 a 29/12/2027 |
| FUN-07 | Mensagem diz “50% na encomenda e 50% na retirada” | APROVADO | |
| FUN-08 | Sem campo de link de referência | APROVADO | 0 campos |
| PRIV-02 | Enviar o pedido não faz nenhuma requisição externa | APROVADO | só abre o WhatsApp |
| SEC-03 | Limites de tamanho dos campos | APROVADO | nome 80 na tela; demais no código |
| SEC-04 | HTML digitado no nome não executa | APROVADO | |
| SEC-05 | Rascunho adulterado é descartado | APROVADO | XXL, recheio falso, nome 5000, data 1999, cupom falso, pagamento falso: todos limpos |
| UX-01 | Tela final com aviso e “Copiar o pedido” | APROVADO | |
| UX-02 | Sem rolagem horizontal em 320–1920 px | APROVADO | 7 telas × 7 larguras (1ª execução achou +1px na tabela da privacidade a 320 px; corrigido) |
| SEO-01 | Páginas novas 200; endereço inexistente 404 | APROVADO | |
| SEO-02 | Título, descrição, canonical, OG, JSON-LD | APROVADO | |
| PRIV-01 | Nenhum recurso externo | APROVADO | |
| A11Y-01 | axe-core WCAG 2.1 A/AA | APROVADO | 0 violações em 7 telas × 2 larguras |

## Não executado
- Testes em Safari/iOS e Android reais: NÃO VERIFICADO (só Chrome headless em viewport de celular).
- Abertura real do WhatsApp: NÃO VERIFICADO (interceptado de propósito).
- Leitor de tela real (VoiceOver/TalkBack): NÃO VERIFICADO.

## Verificação no preview da Vercel
URL: https://sui-cakes-git-auditoria-producao-mavnir-os.vercel.app (deploy `dpl_ETJFg1nCCcHmgRDghGsR8eKB2N3L`, estado READY, ambiente preview).
- Cabeçalhos CSP, X-Frame-Options DENY, Permissions-Policy, COOP e HSTS presentes: APROVADO.
- Os 4 scripts do site batem com os hashes da CSP servida: APROVADO.
- `/condicoes` 200 e endereço inexistente 404 com a página própria: APROVADO.
- Observação: no preview, a Vercel injeta o script da barra de comentários (`vercel.live`). A CSP o bloqueia e isso gera um aviso no console **só no preview**. Em produção esse script não é injetado.
