# Relatório de segurança

Nenhuma credencial é reproduzida neste documento.

## Superfície
Site estático. Entradas do usuário: campos do pedido, fotos (ficam só no aparelho), rascunho em `localStorage`. Saídas: link do WhatsApp e um `POST` para o Supabase.

## Controles

| Controle | Status | Evidência |
|---|---|---|
| HTTPS e HSTS (`max-age=63072000; includeSubDomains; preload`) | APROVADO | Cabeçalho da produção, lido em 26/12/2026 |
| Content-Security-Policy com hash SHA-256 de cada script inline, sem `unsafe-inline` em scripts, sem `unsafe-eval` | APROVADO na branch | `vercel.json`; teste SEC-02: 0 violações em 4 telas e 5 abas |
| `frame-ancestors 'none'` + X-Frame-Options DENY | APROVADO na branch | `vercel.json` |
| Permissions-Policy (câmera, microfone, localização, pagamento, USB) | APROVADO na branch | `vercel.json` |
| Cross-Origin-Opener-Policy `same-origin-allow-popups` (mantém o WhatsApp abrindo) | APROVADO na branch | `vercel.json` |
| nosniff, Referrer-Policy | APROVADO | produção e branch |
| Escape de HTML nos dados digitados | APROVADO | teste SEC-04: payload `<img onerror>` no nome não executou |
| Validação do rascunho salvo (`cleanState`): listas permitidas para produto, tamanho, massa, recheio, decoração, entrega, pagamento, horário e data; remoção de caracteres de controle; limites de tamanho; cupom só `SUI10` | APROVADO na branch | teste SEC-05 |
| Limites `maxlength`: nome 80, endereço 160, observações 600, link 300, frase 16/18 | APROVADO na branch | teste SEC-03 |
| Data entre hoje+3 e hoje+3+365 dias, no campo e na validação | APROVADO na branch | teste FUN-06 |
| Segredos: só a chave publicável do Supabase no frontend (uso previsto) | APROVADO | busca no histórico git e no HTML |
| Supabase: RLS ativo, papel anônimo só insere colunas permitidas, sem leitura | APROVADO | advisors sem alertas (consulta anterior à pausa) |
| `Access-Control-Allow-Origin: *` em arquivos estáticos | NÃO APLICÁVEL | padrão da Vercel para estáticos públicos; não expõe dados |
| MFA na Vercel e no GitHub, proteção da branch `main` | NÃO VERIFICADO | depende da conta da proprietária |

## Riscos residuais
1. **Valor calculado no navegador.** Qualquer pessoa pode editar a mensagem no WhatsApp ou alterar o valor gravado no Supabase. Mitigação atual: o valor aparece como “estimado, sujeito à confirmação da Sueli” no site, na mensagem e nas condições. Mitigação futura possível: recalcular o preço numa Edge Function ou trigger do Supabase.
2. **Gravação anônima no Supabase.** Alguém pode enviar registros falsos (spam). Não expõe dados. Mitigação futura: limite por IP numa Edge Function ou captcha invisível; só se virar problema.
3. **Hash da CSP.** Qualquer mudança no JavaScript exige rodar `python3 tools/csp.py`; sem isso o site para de funcionar no preview. Os testes (SEC-02) acusam isso.

## Fora do escopo autorizado
Pentest externo, DAST contra produção e testes de carga: não executados (regra 6 do pedido). NÃO VERIFICADO.
