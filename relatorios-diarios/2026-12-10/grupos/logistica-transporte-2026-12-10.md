# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-10 21:18 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 26 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 15:19 | `dac8a61` | ArrozbR | fix: empresa_cadastrada tentado de novo quando a empresa ainda não está em public.empresa (L26) |
| 15:19 | `d489c0c` | ArrozbR | chore: um deploy por vez e tentativa na tag da imagem nos workflows (issue #17 do kit) |
| 15:19 | `15cdb38` | ArrozbR | docs: L26 (RLS da 021 e empresa pelo Fornecimentos), RN-08 explícita e situação de 10/12 |
| 16:19 | `6f5bef9` | ArrozbR | docs: permissões da AWS só pela matriz da 021 (kit 58e29f7 e 024 do BDSD) e telas do UX no endereço certo |
| 16:34 | `74a71c2` | ArrozbR | feat: transportadoras-service lê o empresa_atualizada (EV-06) e cria a transportadora das empresas que já exis |
| 16:34 | `34415de` | ArrozbR | docs: empresa_atualizada (EV-06) no relatório, na análise do kit e na explicação 24 |
| 17:14 | `1bcbf7d` | ArrozbR | docs: aprovação do QA na AWS (68 de 68, issue #8) e resposta do grupo de Banco sobre as transportadoras de dem |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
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

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).