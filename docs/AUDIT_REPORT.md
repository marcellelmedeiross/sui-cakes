# Relatório de auditoria — Sui Cakes

Data: 26/12/2026 · Escopo: site https://sui-cakes.vercel.app (repositório `marcellelmedeiross/sui-cakes`)
Base auditada: commit `a855a46` (produção). Correções: branch `auditoria-producao` (1ª rodada `2690e64`; 2ª rodada com as decisões da proprietária). Produção **não foi alterada**.

Legenda: APROVADO · REPROVADO · PENDENTE · NÃO IMPLEMENTADO · NÃO APLICÁVEL · NÃO VERIFICADO

## Arquitetura encontrada
- Site estático de uma página (`index.html` com CSS e JS inline), sem build, sem dependências npm.
- Integrações: link `wa.me` (WhatsApp) e links para Instagram. Até a auditoria, também Google Fonts e uma cópia do pedido gravada no Supabase.
- Rascunho do pedido em `localStorage` (`suicakes-pedido-v6`). Sem cookies, sem analytics.
- Hospedagem Vercel com deploy automático do GitHub `main`.

## Resumo dos achados

| # | Achado | Gravidade | Antes | Depois (branch) |
|---|---|---|---|---|
| A1 | Cópia do pedido gravada no Supabase, projeto pausado | — | REPROVADO | NÃO APLICÁVEL — por decisão da proprietária (26/12), o site só abre o WhatsApp e o pedido é confirmado lá. Gravação removida do código e da CSP |
| A2 | Rascunho adulterado no navegador era aceito (tamanho, recheio, nome de 5.000 caracteres chegavam à mensagem) | MÉDIO | REPROVADO | APROVADO |
| A3 | Sem Content-Security-Policy e sem Permissions-Policy | MÉDIO | REPROVADO | APROVADO |
| A4 | Campos de texto sem limite de tamanho; data sem limite máximo | BAIXO | REPROVADO | APROVADO |
| A5 | Valor calculado no navegador sem aviso de que é estimativa | MÉDIO (CDC) | REPROVADO | APROVADO (risco residual documentado) |
| A6 | Sem política de privacidade nem condições de encomenda | ALTO (LGPD/CDC) | NÃO IMPLEMENTADO | APROVADO — páginas completas com os dados da proprietária |
| A7 | Falta identificação do fornecedor | ALTO (Dec. 7.962/2013) | NÃO IMPLEMENTADO | APROVADO — CNPJ, nome, e-mail e cidade no rodapé e nas páginas. Endereço completo não informado (retirada combinada na confirmação) |
| A8 | Sem regra de cancelamento e reembolso do sinal | ALTO (CDC) | NÃO IMPLEMENTADO | APROVADO — regra redigida a pedido da proprietária; recomenda-se revisão de advogado |
| A9 | Sem informação de alergênicos | MÉDIO | NÃO IMPLEMENTADO | APROVADO — glúten, leite e ovos no cardápio, no resumo do pedido e nas condições |
| A10 | Google Fonts: dado (IP) enviado ao Google e bloqueio de renderização ~740 ms | BAIXO | REPROVADO | APROVADO (fontes locais) |
| A11 | Desempenho mobile 63, DOM com 13.102 elementos | MÉDIO | REPROVADO | Melhorado: 77 e 2.505 elementos |
| A12 | SEO: sem meta description, canonical, Open Graph, dados estruturados, robots, sitemap | BAIXO | REPROVADO | APROVADO |
| A13 | Inconsistência “50% na entrega” vs “50% na retirada” | BAIXO | REPROVADO | APROVADO — tudo “na retirada”, por decisão da proprietária |
| A14 | Recheio “Maracujá & chocolate” menciona massa black; pode haver cobrança dupla com o adicional de R$ 20 | BAIXO (comercial) | NÃO VERIFICADO | PENDENTE — decisão comercial |
| A15 | Sem página 404 própria | BAIXO | NÃO IMPLEMENTADO | APROVADO |
| A16 | Se o WhatsApp não abrir, não havia alternativa | BAIXO (UX) | NÃO IMPLEMENTADO | APROVADO (botão “Copiar o pedido”) |
| A17 | Acessibilidade (axe-core WCAG 2.1 A/AA) | — | APROVADO (0 violações) | APROVADO (0 violações, incluindo páginas novas) |
| A18 | Segredos no repositório ou no site | — | APROVADO (só chave publicável do Supabase) | APROVADO (nenhum no site) |
| A19 | Supabase: RLS só permite inserir; ninguém lê pela internet | — | APROVADO (advisors sem alertas) | NÃO APLICÁVEL (removido) |

## O que não foi feito, por regra do pedido
- Nenhum teste destrutivo, pentest externo ou varredura DAST contra produção.
- Nenhuma alteração de DNS, domínio, preços, prazos, regras comerciais ou identidade visual.
- O projeto Supabase não foi reativado nem apagado; ele deixou de ser usado pelo site.
- Nada foi publicado em produção; a branch tem apenas um preview da Vercel.

Detalhes: `SECURITY_REPORT.md`, `LGPD_COMPLIANCE.md`, `TEST_REPORT.md`, `PERFORMANCE_REPORT.md`, `OWNER_PENDING_ITEMS.md`, `PRODUCTION_READINESS.md`.
