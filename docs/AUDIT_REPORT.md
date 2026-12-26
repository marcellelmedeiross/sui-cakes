# Relatório de auditoria — Sui Cakes

Data: 26/12/2026 · Escopo: site https://sui-cakes.vercel.app (repositório `marcellelmedeiross/sui-cakes`)
Base auditada: commit `a855a46` (produção). Correções: branch `auditoria-producao`, commit `2690e64`. Produção **não foi alterada**.

Legenda: APROVADO · REPROVADO · PENDENTE · NÃO IMPLEMENTADO · NÃO APLICÁVEL · NÃO VERIFICADO

## Arquitetura encontrada
- Site estático de uma página (`index.html` com CSS e JS inline), sem build, sem dependências npm.
- Integrações: link `wa.me` (WhatsApp), gravação do pedido via REST no Supabase (`public.pedidos`, só insert), links para Instagram. Até a auditoria, Google Fonts.
- Rascunho do pedido em `localStorage` (`suicakes-pedido-v6`). Sem cookies, sem analytics.
- Hospedagem Vercel com deploy automático do GitHub `main`.

## Resumo dos achados

| # | Achado | Gravidade | Antes | Depois (branch) |
|---|---|---|---|---|
| A1 | Projeto Supabase **pausado (INACTIVE)**: pedidos não estão sendo gravados | ALTO (operação) | REPROVADO | PENDENTE — exige autorização da proprietária |
| A2 | Rascunho adulterado no navegador era aceito (tamanho, recheio, nome de 5.000 caracteres chegavam à mensagem) | MÉDIO | REPROVADO | APROVADO |
| A3 | Sem Content-Security-Policy e sem Permissions-Policy | MÉDIO | REPROVADO | APROVADO |
| A4 | Campos de texto sem limite de tamanho; data sem limite máximo | BAIXO | REPROVADO | APROVADO |
| A5 | Valor calculado no navegador sem aviso de que é estimativa | MÉDIO (CDC) | REPROVADO | APROVADO (risco residual documentado) |
| A6 | Sem política de privacidade nem condições de encomenda | ALTO (LGPD/CDC) | NÃO IMPLEMENTADO | PENDENTE — páginas criadas com dados a preencher |
| A7 | Falta identificação do fornecedor (nome/CNPJ ou CPF, endereço, e-mail) | ALTO (Dec. 7.962/2013) | NÃO IMPLEMENTADO | PENDENTE — depende da proprietária |
| A8 | Sem regra de cancelamento e reembolso do sinal | ALTO (CDC) | NÃO IMPLEMENTADO | PENDENTE — depende da proprietária |
| A9 | Sem informação de alergênicos | MÉDIO | NÃO IMPLEMENTADO | PENDENTE — depende da proprietária |
| A10 | Google Fonts: dado (IP) enviado ao Google e bloqueio de renderização ~740 ms | BAIXO | REPROVADO | APROVADO (fontes locais) |
| A11 | Desempenho mobile 63, DOM com 13.102 elementos | MÉDIO | REPROVADO | Melhorado: 77 e 2.505 elementos |
| A12 | SEO: sem meta description, canonical, Open Graph, dados estruturados, robots, sitemap | BAIXO | REPROVADO | APROVADO |
| A13 | Inconsistência: “50% na entrega” (passo de pagamento) vs “50% na retirada” (cartão de informações) | BAIXO (comercial) | REPROVADO | PENDENTE — decisão comercial, texto não alterado |
| A14 | Recheio “Maracujá & chocolate” menciona massa black; pode haver cobrança dupla com o adicional de R$ 20 | BAIXO (comercial) | NÃO VERIFICADO | PENDENTE — decisão comercial |
| A15 | Sem página 404 própria | BAIXO | NÃO IMPLEMENTADO | APROVADO |
| A16 | Se o WhatsApp não abrir, não havia alternativa | BAIXO (UX) | NÃO IMPLEMENTADO | APROVADO (botão “Copiar o pedido”) |
| A17 | Acessibilidade (axe-core WCAG 2.1 A/AA) | — | APROVADO (0 violações) | APROVADO (0 violações, incluindo páginas novas) |
| A18 | Segredos no repositório ou no site | — | APROVADO (só chave publicável do Supabase) | APROVADO |
| A19 | Supabase: RLS só permite inserir; ninguém lê pela internet | — | APROVADO (advisors sem alertas) | APROVADO |

## O que não foi feito, por regra do pedido
- Nenhum teste destrutivo, pentest externo ou varredura DAST contra produção.
- Nenhuma alteração de DNS, domínio, preços, prazos, regras comerciais ou identidade visual.
- O projeto Supabase não foi reativado (afeta dados e operação).
- Nada foi publicado em produção; a branch tem apenas um preview da Vercel.

Detalhes: `SECURITY_REPORT.md`, `LGPD_COMPLIANCE.md`, `TEST_REPORT.md`, `PERFORMANCE_REPORT.md`, `OWNER_PENDING_ITEMS.md`, `PRODUCTION_READINESS.md`.
