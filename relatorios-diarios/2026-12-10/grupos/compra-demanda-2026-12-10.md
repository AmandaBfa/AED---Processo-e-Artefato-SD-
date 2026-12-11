# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-10 21:18 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **10 verificações** automáticas no ambiente da AWS de integração: 10 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 00:12 | `29e97d9` | Gabriel | fix(demanda): adaptar ao esquema oficial do BDSD (closes #38) |
| 00:37 | `11b4369` | Gabriel | Merge pull request #40 from LuccaStuart/corrige-banco-demanda |
| 11:22 | `0c9c29d` | Gabriel | docs: exemplos de evento com UUID e documentacao do esquema oficial (closes #39) |
| 11:28 | `fda6141` | Gabriel | Merge pull request #41 from LuccaStuart/docs-contratos-uuid |

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| Comprador consegue criar uma demanda | Falhou | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `demanda-service` responde à verificação de saúde | demanda-service:8104 HTTP 200 |
| Passou | `/api/v1/demandas` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 4 registro(s). |
| Passou | `GET /api/v1/demandas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | Comprador consegue criar uma demanda | POST /api/v1/demandas respondeu 201:  |

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).