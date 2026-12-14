# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **19**. 19 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 19 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #7 | Esclarecer o "pedido de fornecimento entre fornecedor e grupo" | 09/10 | FECHADA hoje |
| #5 | Modelo de dados do fornecimento: origem, estoque, preço e regras de cadastro | 09/10 | FECHADA hoje |
| #72 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | Aberta |
| #69 | Identity: como trocar a senha temporária do fornecedor@b2b.com (primeiro acesso) | 08/12 | Aberta |
| #22 | Protótipo do UX/UI diverge do contrato da API de Produtos e Fornecimentos | 12/11 | Aberta |
| #12 | Kit de infraestrutura: correções e ajustes a pedir ao grupo de Infraestrutura | 26/10 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 07:28 | `cc9ca7b` | Davi Coelho de Alvarenga | Respostas do professor: P-13, P-20 e preço zero (#71) |
| 10:25 | `520e590` | gvicentte | Alinha README e cabeçalho do Relatório Técnico às atualizações recentes |
| 16:40 | `99a25ef` | Rafael Miranda | Produtos consulta a movimentação pela função da migration 021 (#73) |
| 18:59 | `f11dc5d` | Rafael | Adiciona script de validacao E2E na AWS e atualiza situacao nos READMEs |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `fornecimentos-service` responde à verificação de saúde | fornecimentos-service:8103 HTTP 200 |
| Passou | `produtos-service` responde à verificação de saúde | produtos-service:8102 HTTP 200 |
| Passou | `/api/v1/produtos` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/fornecimentos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 7 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 7 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 7 registro(s). |
| Passou | `GET /api/v1/produtos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O escopo CARRIER não tem permissão para esta operação. |
| Passou | Busca de produtos trata ou bloqueia SQLi/XSS em query params (sem 500) | SQLi -> 200 \| XSS -> 403 (403 indica bloqueio pelo WAF) |

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).