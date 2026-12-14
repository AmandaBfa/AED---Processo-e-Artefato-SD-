# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **27**. 27 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 8 | 27 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #56 | Negociação: gravar o vínculo fornecimentos.fornecimento_oferta junto com public.fornecimento | 07/12 | FECHADA hoje |
| #53 | Pedidos e Negociação: conexão Kafka com SASL_SSL para o cluster seguro da Infra (RNF-20) | 05/12 | FECHADA hoje |
| #52 | Fornecimentos: quantidades inteiras e quantidadeReservada sempre 0 | 04/12 | FECHADA hoje |
| #44 | [QA] Migração 0001 da Negociação apaga linhas das tabelas existentes e o anexo de DDL omite cinco diferenças do DR-BD-002 | 30/11 | FECHADA hoje |
| #41 | Negociação: concluir deploy na AWS e validar fluxo pelo gateway | 29/11 | FECHADA hoje |
| #63 | [QA] Sem rota para retirar oferta de teste e sem limpeza de pedidos e negociações na AWS | 10/12 | Aberta |
| #62 | [QA] Demanda recém-criada responde 404/422 no Mercado por alguns segundos | 10/12 | Aberta |
| #61 | [QA] Oferta criada em POST /fornecimentos não aparece na vitrine do Mercado nem abre negociação | 10/12 | Aberta |
| #60 | Negociação: leilão na AWS, telas do portal na API real e fechamento das issues antes da apresentação | 10/12 | Aberta |
| #59 | Mercado: telas do portal na API real e leilão testado na AWS antes da apresentação | 10/12 | Aberta |
| #58 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | Aberta |
| #57 | [QA] svc_negociacao lê e altera tabelas do public, contra o NEG-CA-60 | 08/12 | Aberta |
| #46 | [QA] Reteste na AWS: leituras com p95 de 750 ms (NEG-CA-58) e fechamento em 10,4 s após subir as réplicas (NEG-CA-57) | 30/11 | Aberta |
| #42 | Grupo: consolidar relatório técnico final e documento de requisitos para entrega | 29/11 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 13:01 | `bddec3a` | Caio Almeida | docs(negociacao): #46 CA-57 conta a retomada a partir do /health/ready |
| 13:01 | `16f9e9f` | Caio Almeida | Merge branch 'feat/negociacao-vinculo-oferta' |
| 13:16 | `651e6a7` | Caio Almeida | docs(negociacao): atualiza a documentação com a situação de 10/12 [skip ci] |
| 13:27 | `5a5d5e5` | Caio Almeida | docs(negociacao): enxugar o schema negociacao é tarefa da Negociação [skip ci] |
| 13:39 | `22f6203` | Caio Almeida | test(negociacao): evidência do CA-55 e do CA-61 no modelo atual |
| 13:43 | `3943df4` | Caio Almeida | feat(negociacao): cliente HTTP para as telas do portal [skip ci] |
| 14:18 | `86e2667` | Brunno Alexcson | feat(mercado): cliente HTTP para as telas do portal (UI-UX#24) |
| 17:05 | `d006b70` | Brunno Alexcson | fix(mercado): 404/422 avisam quando o dado ainda não chegou por evento (ESP v0.21) |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `mercado-service` responde à verificação de saúde | mercado-service:8105 HTTP 200 |
| Passou | `pedidos-service` responde à verificação de saúde | pedidos-service:8107 HTTP 200 |
| Passou | `negociacao-service` responde à verificação de saúde | negociacao-service:8106 HTTP 200 |
| Passou | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/pedidos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/pedidos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).