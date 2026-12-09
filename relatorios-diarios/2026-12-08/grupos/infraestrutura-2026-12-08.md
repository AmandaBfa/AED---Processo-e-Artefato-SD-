# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 08/12/2026 (terça-feira) · Gerado em: 2026-12-08 21:50 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **4 verificações** automáticas no ambiente da AWS de integração: 3 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 18:38 | `3b69e72` | Pedro Cardoso | feat(scheduler): enable scheduling for resource optimization during off-peak hours |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Redpanda (Kafka) com brokers suficientes | 3 de 3 brokers no ar (mínimo 2) |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, nó 961 ms |
| Atenção | Certificado HTTPS válido | O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura. |
| Passou | `/.well-known/jwks.json` está publicado | Respondeu 200. |

## Pontos de atenção

- **Certificado HTTPS válido:** O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).