# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 15/12/2026 (terça-feira) · Gerado em: 2026-12-16 18:07 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **5**. 5 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 11 | 10 | 0 | 2 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 1 | 11 | 0 | 0 | 1 | <span class='st-v'>APROVADO</span> |
| 15/12 | 0 | 5 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |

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
Nenhum commit na `main` neste dia.

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Serviços declarados no ar pela prontidão | services: UP |
| Passou | Redpanda (Kafka) com brokers suficientes | redpanda: UP |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, em 872 ms |
| Passou | Certificado HTTPS válido | Certificado aceito, sem aviso no navegador. |
| Passou | `/.well-known/jwks.json` está publicado | Respondeu 200. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).