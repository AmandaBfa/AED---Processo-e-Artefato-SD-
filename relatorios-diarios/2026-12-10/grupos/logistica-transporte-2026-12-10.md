# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **26**. 26 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 7 | 26 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como transportador (Transportadora B2B Integracao / CARRIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |

### No registro de falhas do QA
| ID | Falha | Prioridade | Situação |
|---|---|---|---|
| BUG‑LOG‑002 | Violação dos thresholds de latência `p95` sob carga em ambiente local (WSL2 / 3,72 GiB RAM) | — | ABERTO — Aberto (ressalva de desempenho documentada pelo grupo em `docs/07-relatorio-tecnico.md` §11.3 e §13) |
| IMP‑INFRA‑001 | Integração local acoplada ao kit compartilhado da Infraestrutura | — | ABERTO — Bloqueado (responsabilidade externa — Infraestrutura) |
| IMP‑EXT‑001 | Integração ponta a ponta na AWS: ausência de transportadoras homologadas | — | ABERTO — Bloqueado (dependência externa entre grupos — `Identity-Service` / `BDSD` e `Compra e Demanda`) |
| BUG‑LOG‑001 | Build limpo falhava com HTTP 500 em todas as rotas por dependências não fixadas | — | Resolvido — Corrigido e validado |
| BUG‑LOG‑003 | Divergências pontuais de documentação frente à implementação atual | — | Resolvido — Corrigido e validado |
| BUG‑AWS‑LOG‑001 | Erro interno HTTP 500 na AWS de integração em todas as rotas dependentes de `transportadoras.transportadora` e `logistica.solicitacao_frete` (divergência de schema L25/BDSD) | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑001 | Condição de corrida entre cancelamento de pedido e abertura de frete | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑002 | Peso de `0,001 kg` arredondado indevidamente para `0,00` | — | Resolvido — Corrigido e validado |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #8 | [QA] BUG-AWS-LOG-001 (Crítico): HTTP 500 na AWS de integração nas rotas de Logística e Transportadoras (status RECUSADO) | 09/12 | FECHADA hoje |
| #7 | Banco: transportadora sem empresa e origem/destino da solicitação | 07/12 | Aberta |
| #5 | Perguntas ao professor e decisões da turma (P1, P2, P3, P5 e formato dos erros) | 23/11 | Aberta |
| #4 | Logística × Autenticação: tipos de carga no empresa_cadastrada e refresh com contexto | 23/11 | Aberta |
| #3 | Logística × Banco de Dados: aplicar as migrações dos schemas logistica e transportadoras | 23/11 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 15:19 | `dac8a61` | ArrozbR | fix: empresa_cadastrada tentado de novo quando a empresa ainda não está em public.empresa (L26) |
| 15:19 | `d489c0c` | ArrozbR | chore: um deploy por vez e tentativa na tag da imagem nos workflows (issue #17 do kit) |
| 15:19 | `15cdb38` | ArrozbR | docs: L26 (RLS da 021 e empresa pelo Fornecimentos), RN-08 explícita e situação de 10/12 |
| 16:19 | `6f5bef9` | ArrozbR | docs: permissões da AWS só pela matriz da 021 (kit 58e29f7 e 024 do BDSD) e telas do UX no endereço certo |
| 16:34 | `74a71c2` | ArrozbR | feat: transportadoras-service lê o empresa_atualizada (EV-06) e cria a transportadora das empresas que já exis |
| 16:34 | `34415de` | ArrozbR | docs: empresa_atualizada (EV-06) no relatório, na análise do kit e na explicação 24 |
| 17:14 | `1bcbf7d` | ArrozbR | docs: aprovação do QA na AWS (68 de 68, issue #8) e resposta do grupo de Banco sobre as transportadoras de dem |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).