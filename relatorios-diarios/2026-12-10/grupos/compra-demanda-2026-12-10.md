# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **10**. 10 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 10 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| Comprador consegue criar uma demanda | Falhou | 07/12 | Corrigido (passou em 10/12) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #39 | [QA] Exemplos de evento de demanda em comum/contratos usam ids que não são UUID e o schema do Mercado rejeita | 08/12 | FECHADA hoje |
| #38 | [QA] GET /api/v1/demandas responde 500 na AWS para perfis com escopo BUYER | 08/12 | FECHADA hoje |
| #37 | Banco: comprador em public.empresa para gravar demanda | 07/12 | FECHADA hoje |
| #11 | [Modelo de dados] Rascunho das tabelas do schema demanda, para aprovação do grupo de Banco | 26/11 | FECHADA hoje |
| #35 | Adaptar demanda-service ao desenho da migração 006 do Banco | 06/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 00:12 | `29e97d9` | Gabriel | fix(demanda): adaptar ao esquema oficial do BDSD (closes #38) |
| 00:37 | `11b4369` | Gabriel | Merge pull request #40 from LuccaStuart/corrige-banco-demanda |
| 11:22 | `0c9c29d` | Gabriel | docs: exemplos de evento com UUID e documentacao do esquema oficial (closes #39) |
| 11:28 | `fda6141` | Gabriel | Merge pull request #41 from LuccaStuart/docs-contratos-uuid |

## Mudanças em relação ao último teste válido
| Verificação | Antes | Agora |
|---|---|---|
| `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Falhou (09/12) | Passou |
| `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Falhou (09/12) | Passou |
| `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Falhou (09/12) | Passou |
| Comprador consegue criar uma demanda | Falhou (09/12) | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `demanda-service` responde à verificação de saúde | demanda-service:8104 HTTP 200 |
| Passou | `/api/v1/demandas` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 5 registro(s). |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 5 registro(s). |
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
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).