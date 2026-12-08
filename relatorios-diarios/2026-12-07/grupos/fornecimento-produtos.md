# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-08 00:01 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **18 verificações** automáticas no ambiente da AWS de integração: 18 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 08:45 | `7117a22` | Davi Coelho de Alvarenga | Usa as migrações 008 e 012 do BDSD (#61) |
| 09:23 | `166497d` | Davi Coelho de Alvarenga | Carga de teste de empresas para o grupo de BD (#62) |
| 11:03 | `cbcd637` | gvicentte | Adicionado o nome do professor que ministra a disciplina |
| 13:09 | `4ef7427` | Davi Coelho de Alvarenga | BDSD 0c58e32 no CI e endereço principal com cidade e UF (#64) |
| 19:50 | `51bb195` | Davi Coelho de Alvarenga | Origem no cadastro da oferta e BDSD ecb46be no CI (#65) |
| 20:18 | `616f7d8` | Davi Coelho de Alvarenga | Empresa não cadastrada sem origem, teste de fumaça e Status Report 03 (#66) |
| 20:24 | `315ea83` | Davi Coelho de Alvarenga | Status Report 03: problemas com o banco (#67) |
| 21:45 | `a9eac37` | Davi Coelho de Alvarenga | README e testes do relatório atualizados (#68) |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `fornecimentos-service` responde à verificação de saúde | fornecimentos-service:8103 HTTP 200 |
| Passou | `produtos-service` responde à verificação de saúde | produtos-service:8102 HTTP 200 |
| Passou | `/api/v1/produtos` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/fornecimentos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O escopo CARRIER não tem permissão para esta operação. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).