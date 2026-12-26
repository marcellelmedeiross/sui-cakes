# Prontidão para produção

**Veredito: NÃO PRONTO para substituir a produção sem as decisões da proprietária.**
A parte técnica está pronta e testada; faltam dados empresariais e autorizações.

| Área | Status | Motivo |
|---|---|---|
| Funcionamento do pedido | APROVADO | FUN-01 a FUN-06 |
| Gravação dos pedidos | REPROVADO | Supabase pausado |
| Segurança do site | APROVADO | SEC-01 a SEC-05; riscos residuais em `SECURITY_REPORT.md` |
| LGPD | PENDENTE | dados da controladora, retenção, canal |
| CDC / comércio eletrônico | PENDENTE | identificação, cancelamento, alergênicos |
| Acessibilidade | APROVADO | axe 0 violações |
| Desempenho | APROVADO com ressalva | mobile 77; LCP 3,2 s pelo vídeo da capa |
| SEO | APROVADO | |
| Testes em aparelhos reais | NÃO VERIFICADO | |
| Monitoramento | NÃO IMPLEMENTADO | aguardando decisão |
| Conta (MFA, proteção de branch) | NÃO VERIFICADO | |

Caminho mais curto: reativar o Supabase → preencher pendências → testar o preview no celular → merge.
