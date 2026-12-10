# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 09/12/2026 (quarta-feira) · Gerado em: 2026-12-09 23:08 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **5 verificações** automáticas no ambiente da AWS de integração: 3 passaram, 0 falharam, 2 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Gateway envia cabeçalhos básicos de segurança HTTP | novo | Atenção |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Redpanda (Kafka) com brokers suficientes | 3 de 3 brokers no ar (mínimo 2) |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, nó 991 ms |
| Atenção | Certificado HTTPS válido | O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura. |
| Passou | `/.well-known/jwks.json` está publicado | Respondeu 200. |
| Atenção | Gateway envia cabeçalhos básicos de segurança HTTP | Ausentes em /health/ready: x-content-type-options, x-frame-options |

## Pontos de atenção

- **Certificado HTTPS válido:** O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.
- **Gateway envia cabeçalhos básicos de segurança HTTP:** Ausentes em /health/ready: x-content-type-options, x-frame-options

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).