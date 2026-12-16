# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 15/12/2026 (terça-feira) · Gerado em: 2026-12-16 18:07 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **24**. 21 passaram, 0 falharam, 0 com atenção, 3 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 7 | 26 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 3 | 25 | 0 | 0 | 2 | <span class='st-v'>APROVADO</span> |
| 15/12 | 1 | 21 | 0 | 0 | 3 | <span class='st-a'>ATENÇÃO</span> |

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
| BUG‑LOG‑001 | Build limpo falhava com HTTP 500 em todas as rotas por dependências não fixadas | — | Resolvido — Corrigido e validado |
| BUG‑LOG‑003 | Divergências pontuais de documentação frente à implementação atual | — | Resolvido — Corrigido e validado |
| BUG‑AWS‑LOG‑001 | Erro interno HTTP 500 na AWS de integração em todas as rotas dependentes de `transportadoras.transportadora` e `logistica.solicitacao_frete` (divergência de schema L25/BDSD) | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑001 | Condição de corrida entre cancelamento de pedido e abertura de frete | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑002 | Peso de `0,001 kg` arredondado indevidamente para `0,00` | — | Resolvido — Corrigido e validado |
| IMP‑EXT‑001 | Integração ponta a ponta na AWS: transportadora e entrega reais validadas (13/12); ressalva externa sobre endereço antigo do ALB (11/12) | — | Resolvido — Superado para Logística em 13/12/2026 (pendência residual restrita à URL do ALB antigo na coleta automática de QA / Infraestrutura) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #7 | Banco: transportadora sem empresa e origem/destino da solicitação | 07/12 | Aberta |
| #5 | Perguntas ao professor e decisões da turma (P1, P2, P3, P5 e formato dos erros) | 23/11 | Aberta |
| #4 | Logística × Autenticação: tipos de carga no empresa_cadastrada e refresh com contexto | 23/11 | Aberta |
| #3 | Logística × Banco de Dados: aplicar as migrações dos schemas logistica e transportadoras | 23/11 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 22:28 | `480a282` | ArrozbR | docs: relatório técnico final (integrantes, uso de IA, como reproduzir, validação na AWS e situação atualizada |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Inconclusivo | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Inconclusivo | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Inconclusivo | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 1 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Pontos de atenção

- **`GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo
- **`GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo
- **`GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (O token de acesso expirou. Faça login de novo.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).