# Conformidade LGPD e CDC

Isto não é parecer jurídico. As páginas criadas usam só fatos verificáveis do site; o que depende da proprietária está marcado como **[PENDENTE]** nas próprias páginas.

## Dados tratados (inventário)

| Dado | Onde | Finalidade | Base legal sugerida |
|---|---|---|---|
| Escolhas do pedido, data, horário, pagamento, observações, link | Navegador (rascunho), mensagem WhatsApp, Supabase (São Paulo) | Atender a encomenda | Art. 7º, V |
| Nome | Mensagem, Supabase | Identificar o pedido | Art. 7º, V |
| Endereço (só Uber Flash) | Mensagem, Supabase | Entrega | Art. 7º, V |
| Fotos de referência | Só no aparelho da cliente | A cliente anexa no WhatsApp se quiser | — |
| IP e navegador | Logs da Vercel | Operação e segurança | Art. 7º, IX |

Não há cookies, analytics, pixels nem rastreadores (teste PRIV-01: nenhum recurso externo carregado). As fontes do Google foram retiradas, então o IP do visitante não vai mais ao Google.

## Checklist

| Item | Status |
|---|---|
| Política de privacidade publicada | PENDENTE — `privacidade.html` criada na branch; faltam dados da controladora, e-mail, prazo de retenção e prazo de resposta |
| Identificação da controladora | PENDENTE |
| Canal para direitos do titular (art. 18) | PENDENTE — WhatsApp já informado; e-mail a definir |
| Prazo de retenção dos pedidos | PENDENTE — proprietária decide; depois, criar rotina de exclusão no Supabase |
| Minimização de dados | APROVADO — só o necessário para o pedido; fotos não são enviadas |
| Banner de cookies | NÃO APLICÁVEL — o site não usa cookies |
| Segurança dos dados (art. 46) | APROVADO — ver `SECURITY_REPORT.md` |
| Transferência internacional | NÃO VERIFICADO — Vercel (logs) e WhatsApp/Meta podem tratar dados fora do Brasil; citar na política se a proprietária confirmar |
| Identificação do fornecedor (Dec. 7.962/2013, art. 2º) | PENDENTE |
| Condições claras: preço, prazos, pagamento, entrega | APROVADO na branch — `condicoes.html` reúne as regras que já estavam no site |
| Cancelamento e reembolso | PENDENTE — regra não existe; não foi inventada |
| Direito de arrependimento (CDC art. 49) | PENDENTE — avaliar com advogado; produto perecível e personalizado |
| Alergênicos | PENDENTE |
| Preço final confirmado antes do pagamento | APROVADO — site e mensagem dizem que o valor é estimativa confirmada pela Sueli |
