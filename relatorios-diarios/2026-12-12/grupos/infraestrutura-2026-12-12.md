# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 12/12/2026 (sábado) · Gerado em: 2026-12-12 23:17 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **4 verificações** automáticas no ambiente da AWS de integração: 0 passaram, 1 falharam, 2 com atenção, 1 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `/.well-known/jwks.json` está publicado | Respondeu 403. | — |

## O que mudou no código hoje
_Não foi possível ler os commits deste grupo._

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Atenção | Certificado HTTPS válido | O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura. |
| Falhou | `/.well-known/jwks.json` está publicado | Respondeu 403. |
| Atenção | Gateway envia cabeçalhos básicos de segurança HTTP | Ausentes em /health/ready: x-content-type-options, x-frame-options |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).
- **Certificado HTTPS válido:** O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.
- **Gateway envia cabeçalhos básicos de segurança HTTP:** Ausentes em /health/ready: x-content-type-options, x-frame-options

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).