# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 11/12/2026 (sexta-feira) · Gerado em: 2026-12-11 23:01 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **12 verificações** automáticas no ambiente da AWS de integração: 2 passaram, 3 falharam, 5 com atenção, 2 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `/.well-known/jwks.json` está publicado | Respondeu 403. | — |
| 2 | Todos os componentes no ar (0 serviços, banco e Redpanda) | serviços fora: nenhum; banco: None; Redpanda: None/None | — |
| 3 | Redpanda com todos os brokers alcançáveis | None/None (mínimo None) | — |

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 00:00 | `f0e866e` | Pedro Cardoso | fix(infra): corrigir IMDSv2 hop limit (ADOT/X-Ray), filtro CW Agent, HEALTH_STRICT_MODE, SGs/logs KMS, CI e at |

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Ambiente da AWS no ar | novo | Inconclusivo |
| `/.well-known/jwks.json` está publicado | Inconclusivo | Falhou |
| Gateway envia cabeçalhos básicos de segurança HTTP | Passou | Atenção |
| Acesso por HTTP é redirecionado para HTTPS | novo | Passou |
| Todos os componentes no ar (0 serviços, banco e Redpanda) | novo | Falhou |
| Redpanda com todos os brokers alcançáveis | novo | Falhou |
| Verificação de saúde responde em menos de 2 s | novo | Passou |
| Load balancer distribui entre mais de uma instância | novo | Inconclusivo |
| Rota inexistente da API responde 404/401, nunca 5xx | novo | Atenção |
| HTTPS com cabeçalho Strict-Transport-Security | novo | Atenção |
| Certificado HTTPS válido (confiado pelo navegador) | novo | Atenção |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Atenção | Certificado HTTPS válido | O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura. |
| Falhou | `/.well-known/jwks.json` está publicado | Respondeu 403. |
| Atenção | Gateway envia cabeçalhos básicos de segurança HTTP | Ausentes em /health/ready: x-content-type-options, x-frame-options |
| Passou | Acesso por HTTP é redirecionado para HTTPS | HTTP 301 → https://portal-b2b.printf-pedro.com.br:443/ |
| Falhou | Todos os componentes no ar (0 serviços, banco e Redpanda) | serviços fora: nenhum; banco: None; Redpanda: None/None |
| Falhou | Redpanda com todos os brokers alcançáveis | None/None (mínimo None) |
| Passou | Verificação de saúde responde em menos de 2 s | 650 ms (interno: None ms) |
| Inconclusivo | Load balancer distribui entre mais de uma instância | instâncias vistas em 8 chamadas: - |
| Atenção | Rota inexistente da API responde 404/401, nunca 5xx | HTTP 403 |
| Atenção | HTTPS com cabeçalho Strict-Transport-Security | ausente |
| Atenção | Certificado HTTPS válido (confiado pelo navegador) | [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'portal-b2b-integracao-alb-846612406.us-ea |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).
- **Certificado HTTPS válido:** O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.
- **Gateway envia cabeçalhos básicos de segurança HTTP:** Ausentes em /health/ready: x-content-type-options, x-frame-options
- **Load balancer distribui entre mais de uma instância:** instâncias vistas em 8 chamadas: -
- **Rota inexistente da API responde 404/401, nunca 5xx:** HTTP 403
- **HTTPS com cabeçalho Strict-Transport-Security:** ausente
- **Certificado HTTPS válido (confiado pelo navegador):** [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'portal-b2b-integracao-alb-846612406.us-ea

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).