# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 16/12/2026 (quarta-feira) · Gerado em: 2026-12-16 17:28 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **12**. 11 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 1 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 11 | 10 | 0 | 2 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 1 | 11 | 0 | 0 | 1 | <span class='st-v'>APROVADO</span> |
| 15/12 | 0 | 5 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 16/12 | 1 | 11 | 0 | 0 | 1 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Certificado HTTPS válido | Atenção | 07/12 | Corrigido (passou em 14/12) |
| Gateway envia cabeçalhos básicos de segurança HTTP | Atenção | 09/12 | Corrigido (passou em 10/12) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #20 | Identity: criar o tópico usuario_atualizado (compactado, como empresa_atualizada) | 14/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 15:44 | `bf883af` | Pedro Cardoso | docs(infra): alinhar documentacao com estado real na AWS, remover detalhes fora da jurisdicao (BD/Frontend) e  |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Serviços declarados no ar pela prontidão | services: UP |
| Passou | Redpanda (Kafka) com brokers suficientes | redpanda: UP |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, em 713 ms |
| Passou | Certificado HTTPS válido | Certificado aceito, sem aviso no navegador. |
| Passou | `/.well-known/jwks.json` está publicado | Respondeu 200. |
| Passou | Gateway envia cabeçalhos básicos de segurança HTTP | Cabeçalhos presentes. |
| Passou | Acesso por HTTP é redirecionado para HTTPS | HTTP 301 → https://portal-b2b.printf-pedro.com.br:443/login |
| Passou | Verificação de saúde responde em menos de 2 s | mediana de 240 ms em 8 chamadas |
| Passou | Load balancer distribui entre mais de uma instância | instâncias vistas em 8 chamadas: app1, app2 |
| Não testado | Redpanda com todos os brokers alcançáveis | A resposta pública só informa "redpanda: UP". O número de brokers deixou de ser público (medida de segurança da Infra). |
| Passou | Rota inexistente da API responde 404/401, nunca 5xx | HTTP 404 |
| Passou | HTTPS com cabeçalho Strict-Transport-Security | max-age=31536000; includeSubDomains |

## Pontos de atenção

- **Redpanda com todos os brokers alcançáveis:** A resposta pública só informa "redpanda: UP". O número de brokers deixou de ser público (medida de segurança da Infra).

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).