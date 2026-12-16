# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 14/12/2026 (segunda-feira) · Gerado em: 2026-12-16 17:24 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **30**. 27 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 3 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 8 | 27 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 4 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 9 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 2 | 27 | 0 | 0 | 3 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #63 | [QA] Sem rota para retirar oferta de teste e sem limpeza de pedidos e negociações na AWS | 10/12 | FECHADA hoje |
| #62 | [QA] Demanda recém-criada responde 404/422 no Mercado por alguns segundos | 10/12 | FECHADA hoje |
| #61 | [QA] Oferta criada em POST /fornecimentos não aparece na vitrine do Mercado nem abre negociação | 10/12 | FECHADA hoje |
| #66 | [QA] Leilão sem lance e venda direta recusada geram pedido CANCELADO sem comprador | 14/12 | Aberta |
| #65 | [QA] Negociação responde 404 sem aviso de espera logo depois de abrir a venda direta | 14/12 | Aberta |
| #57 | [QA] svc_negociacao lê e altera tabelas do public, contra o NEG-CA-60 | 08/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 20:33 | `5a5707b` | Brunno Alexcson | docs(mercado): versão final do relatório com o fluxo pelo portal de 14/12 e pendências atualizadas [skip ci] |
| 20:39 | `afbf061` | Caio Almeida | docs: #42 Negociação e Pedidos com o relatório final do QA de 14/12 [skip ci] |

## Mudanças em relação ao último teste válido
| Verificação | Antes | Agora |
|---|---|---|
| Nenhuma negociação tem dois pedidos para o mesmo fornecimento | novo | Passou |
| Preço e quantidade das ofertas iguais em Fornecimentos e no Mercado | novo | Passou |
| Negociações iguais no Mercado e na Negociação | novo | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/pedidos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 9 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 9 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 9 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 9 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | Nenhuma negociação tem dois pedidos para o mesmo fornecimento | 19 pedidos conferidos; repetidos: nenhum |
| Passou | Preço e quantidade das ofertas iguais em Fornecimentos e no Mercado | 8 ofertas comparadas; diferentes: nenhuma |
| Passou | Negociações iguais no Mercado e na Negociação | 19 negociações comparadas; diferentes: nenhuma |
| Não testado | Uma empresa não abre pedidos de outra pelo id | 9 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa |
| Não testado | Uma empresa não abre negociações de outra pelo id | 6 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa |
| Não testado | Uma empresa não abre negociações do Mercado de outra pelo id | 6 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa |

## Pontos de atenção

- **Uma empresa não abre pedidos de outra pelo id:** 9 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa
- **Uma empresa não abre negociações de outra pelo id:** 6 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa
- **Uma empresa não abre negociações do Mercado de outra pelo id:** 6 tentativas bloqueadas (403/404), 0 delas com o mesmo perfil da dona; acessos indevidos: nenhum; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).