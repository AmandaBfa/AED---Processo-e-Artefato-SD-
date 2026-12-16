# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 15/12/2026 (terça-feira) · Gerado em: 2026-12-16 18:07 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **24**. 21 passaram, 0 falharam, 0 com atenção, 3 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 8 | 27 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 4 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 9 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 2 | 27 | 0 | 0 | 3 | <span class='st-v'>APROVADO</span> |
| 15/12 | 0 | 21 | 0 | 0 | 3 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #66 | [QA] Leilão sem lance e venda direta recusada geram pedido CANCELADO sem comprador | 14/12 | FECHADA hoje |
| #65 | [QA] Negociação responde 404 sem aviso de espera logo depois de abrir a venda direta | 14/12 | FECHADA hoje |
| #57 | [QA] svc_negociacao lê e altera tabelas do public, contra o NEG-CA-60 | 08/12 | FECHADA hoje |

## O que mudou no código no dia
Nenhum commit na `main` neste dia.

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/pedidos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Inconclusivo | `GET /api/v1/mercado/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Inconclusivo | `GET /api/v1/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Inconclusivo | `GET /api/v1/pedidos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |

## Pontos de atenção

- **`GET /api/v1/mercado/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo
- **`GET /api/v1/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo
- **`GET /api/v1/pedidos` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** Respondeu 401 (Token de acesso ausente ou inválido.) depois de uma queda de conexão nesta mesma conta: o token expirou durante o teste, não é defeito do grupo

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).