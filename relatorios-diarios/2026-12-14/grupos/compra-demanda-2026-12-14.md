# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 14/12/2026 (segunda-feira) · Gerado em: 2026-12-14 20:02 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **11**. 10 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 10 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 4 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 5 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 0 | 10 | 0 | 1 | 0 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Demandas iguais em Compra e Demanda e no Mercado | Atenção | 14/12 | Aberto |
| `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| Comprador consegue criar uma demanda | Falhou | 07/12 | Corrigido (passou em 10/12) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #45 | [QA] Demandas abertas: produtoId fora do formato UUID responde 200 e o resumo ecoa o valor enviado | 14/12 | Aberta |
| #35 | Adaptar demanda-service ao desenho da migração 006 do Banco | 06/12 | Aberta |

## O que mudou no código no dia
Nenhum commit na `main` neste dia.

## Mudanças em relação ao último teste válido
| Verificação | Antes | Agora |
|---|---|---|
| Demandas iguais em Compra e Demanda e no Mercado | novo | Atenção |
| Uma empresa não abre demandas de outra pelo id | novo | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/demandas` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 8 registro(s). |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 8 registro(s). |
| Passou | `GET /api/v1/demandas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | Comprador consegue criar uma demanda | POST /api/v1/demandas respondeu 201:  |
| Atenção | Demandas iguais em Compra e Demanda e no Mercado | 36 demandas comparadas; diferentes: ef28b256: 2 pacote na Demanda, 2 KG no Mercado; 225d2506: 2 pote na Demanda, 2 TON no Mercado; mais 3 já canceladas com unidade diferente |
| Passou | Uma empresa não abre demandas de outra pelo id | 40 tentativas bloqueadas (403/404), 15 delas com o mesmo perfil da dona; acessos indevidos: nenhum |

## Pontos de atenção

- **Demandas iguais em Compra e Demanda e no Mercado:** 36 demandas comparadas; diferentes: ef28b256: 2 pacote na Demanda, 2 KG no Mercado; 225d2506: 2 pote na Demanda, 2 TON no Mercado; mais 3 já canceladas com unidade diferente

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).