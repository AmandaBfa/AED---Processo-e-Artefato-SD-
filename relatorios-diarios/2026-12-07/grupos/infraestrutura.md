# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-08 00:01 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **4 verificações** automáticas no ambiente da AWS de integração: 3 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 00:02 | `9f37b77` | Pedro Cardoso | feat(infra): suporte RS256/env do usuarios-service e topico usuario_cadastrado (issue #10) |
| 00:24 | `1140f18` | Pedro Cardoso | fix(kafka): ler .env sem source em init_topics.sh |
| 10:31 | `6f1c813` | Pedro Cardoso | feat: update AWS configurations for production readiness, including RDS rotation and active app nodes |
| 10:52 | `80a3669` | Pedro Cardoso | feat: add SSM tunnel commands for PgAdmin, Kafka UI, and Uptime Kuma in Makefile and aws-ops.sh |
| 11:39 | `3425b70` | Pedro Cardoso | feat: add AWS demo test scripts for borda, rate limiting, redpanda, security, and failover |
| 13:56 | `55e09a7` | Pedro Cardoso | chore(infra): evidência RTO hml e melhorias de QA (infra-check, Gitleaks no CI e README) |
| 18:37 | `5dd25b5` | Flaelisnanda Dacio | feat(infra): adiciona PEDIDOS_BDSD_HIBRIDO=1 no pedidos-service da AWS (issue #3) |
| 20:25 | `471169f` | Antoniel Andrade | fix(gatway): adiciona rotas do Identity |
| 21:09 | `e68f5a1` | Pedro Cardoso | fix(frontends): configurar AUTH_MODE=identity, SESSION_SECRET e proxies internos na AWS |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Redpanda (Kafka) com brokers suficientes | 3 de 3 brokers no ar (mínimo 2) |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, nó 1004 ms |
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