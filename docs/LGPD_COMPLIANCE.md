# Conformidade LGPD e CDC

Isto não é parecer jurídico. A regra de cancelamento foi redigida a pedido da proprietária; recomenda-se revisão por advogado.

## Dados tratados

| Dado | Onde | Finalidade | Base legal |
|---|---|---|---|
| Escolhas do pedido, data, horário, pagamento, observações | Rascunho no navegador da cliente e mensagem no WhatsApp | Atender a encomenda | Art. 7º, V |
| Nome | Mensagem no WhatsApp | Identificar o pedido | Art. 7º, V |
| Endereço (só Uber Flash) | Mensagem no WhatsApp | Entrega | Art. 7º, V |
| Fotos de referência | Só no aparelho da cliente | Ela anexa no WhatsApp se quiser | — |
| IP e navegador | Logs da Vercel | Operação e segurança | Art. 7º, IX |

O site não grava pedidos em banco de dados, não usa cookies, analytics nem rastreadores, e não carrega nada de fora (testes PRIV-01 e PRIV-02).

## Checklist

| Item | Status |
|---|---|
| Política de privacidade | APROVADO na branch (`/privacidade`) |
| Identificação da controladora (Sueli Pereira Leite, CNPJ 60.178.521/0001-65) | APROVADO |
| Canal para direitos do titular (WhatsApp e e-mail; resposta em até 15 dias, art. 19) | APROVADO |
| Retenção | APROVADO — o site não guarda dados; conversas no WhatsApp pelo tempo necessário ao atendimento e às obrigações legais |
| Minimização | APROVADO — link de referência removido; fotos não saem do aparelho |
| Aviso de privacidade / cookies | APROVADO — o site não usa cookies; aviso na 1ª visita pede permissão para guardar o rascunho no aparelho (“Aceitar” / “Não guardar”), escolha revogável pelo rodapé; o envio do pedido pede aceite das condições e da política |
| Transferência internacional (Vercel, WhatsApp/Meta) | NÃO VERIFICADO — citar na política se quiser máxima transparência |
| Identificação do fornecedor (Dec. 7.962/2013) | APROVADO, exceto endereço físico completo (não informado; retirada combinada na confirmação) |
| Preço, prazos, pagamento (Pix, cartão, dinheiro), retirada e entrega | APROVADO (`/condicoes`) |
| Cancelamento e reembolso | APROVADO — tabela por prazo em `/condicoes#cancelamento` |
| Direito de arrependimento (CDC art. 49) | PARCIAL — a regra devolve 100% até 24 h após o sinal (se a produção não começou) e com mais de 7 dias de antecedência. Produtos perecíveis e personalizados têm tratamento discutido na jurisprudência; validar com advogado |
| Alergênicos | APROVADO — todos: glúten, leite, ovos; oleaginosas em nozes/Nutella/Kinder Bueno; soja em Nutella/Kinder Bueno/Oreo (rótulos dos fabricantes); sem amendoim |
| Valor final confirmado antes do pagamento | APROVADO |
