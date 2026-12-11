# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-10 23:05 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **5 verificações** automáticas no ambiente da AWS de integração: 3 passaram, 0 falharam, 1 com atenção, 1 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 09:16 | `1f6cc61` | Pedro Cardoso | fix(gateway): adicionar cabecalhos basicos de seguranca HTTP em todas as rotas |
| 12:11 | `849af5d` | Pedro Cardoso | fix(infra): CORS Identity, X-Forwarded-For seguro, topico empresa_atualizada e hardening JWT (issues #11 #13 # |
| 14:25 | `4864a8e` | Pedro Cardoso | docs(infra): atualizar contagem de 30 topicos, 5 segredos, dominio ACM e guias de deploy |
| 15:20 | `58e29f7` | Rael | Preserva as permissões por coluna das tabelas com RLS |
| 15:46 | `e9ebc9b` | Pedro Cardoso | Merge pull request #18 from Rael-MiBo/codex/34-contrato-rls |
| 15:47 | `9e89348` | Pedro Cardoso | fix(gateway): evitar duplicacao de X-Correlation-Id e ajustar validacao de borda (issue #16) |
| 15:48 | `64f18aa` | Pedro Cardoso | fix(ci): adicionar concurrency, GITHUB_RUN_ATTEMPT na tag ECR e flock no deploy (issue #17) |
| 16:06 | `ccb0779` | Pedro Cardoso | fix(infra): injetar PEDIDOS_BASE_URL (e demais servicos) no frontends e absolute_redirect off no Nginx AWS (is |
| 16:09 | `61d2afa` | Pedro Cardoso | fix(ci): recriar container gateway no rolling sync para recarregar bind mounts do nginx.aws.conf (issue #19) |
| 18:54 | `ece3132` | Pedro Cardoso | fix(gateway): adicionar cabecalho HSTS em HTTPS e fallback 404 para rotas inexistentes sob /api/v1/ |

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| `/.well-known/jwks.json` está publicado | Passou | Inconclusivo |
| Gateway envia cabeçalhos básicos de segurança HTTP | Atenção | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Redpanda (Kafka) com brokers suficientes | 3 de 3 brokers no ar (mínimo 2) |
| Passou | Verificação geral de prontidão (`/health/ready`) | status READY, nó 1190 ms |
| Atenção | Certificado HTTPS válido | O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura. |
| Inconclusivo | `/.well-known/jwks.json` está publicado | Respondeu None. |
| Passou | Gateway envia cabeçalhos básicos de segurança HTTP | Cabeçalhos presentes. |

## Pontos de atenção

- **Certificado HTTPS válido:** O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.
- **`/.well-known/jwks.json` está publicado:** Respondeu None.

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).