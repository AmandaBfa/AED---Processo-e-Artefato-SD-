# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 14/12/2026 (segunda-feira) · Gerado em: 2026-12-16 17:24 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **19**. 17 passaram, 0 falharam, 2 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 19 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 4 | 17 | 0 | 2 | 0 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Toda oferta ativa de Fornecimentos aparece no Mercado | Atenção | 14/12 | Aberto |
| Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L) | Atenção | 14/12 | Aberto |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #74 | Consulta de demandas abertas por produto para o fornecedor (`GET /api/v1/demandas/abertas`) | 12/12 | FECHADA hoje |
| #69 | Identity: como trocar a senha temporária do fornecedor@b2b.com (primeiro acesso) | 08/12 | FECHADA hoje |
| #22 | Protótipo do UX/UI diverge do contrato da API de Produtos e Fornecimentos | 12/11 | FECHADA hoje |
| #72 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | Aberta |
| #12 | Kit de infraestrutura: correções e ajustes a pedir ao grupo de Infraestrutura | 26/10 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 07:42 | `398ecf3` | Davi Coelho de Alvarenga | Tira o endereço antigo do ALB do teste E2E e do README do kit (#75) |
| 11:38 | `cb7f12b` | Davi Coelho de Alvarenga | Adiciona a matriz de rastreabilidade de Produtos e Fornecimentos (#76) |
| 20:11 | `b423609` | gvicentte | fix: itens duplicados |
| 20:28 | `6efcd5a` | gvicentte | fix: erros amigáveis |

## Mudanças em relação ao último teste válido
| Verificação | Antes | Agora |
|---|---|---|
| Toda oferta ativa de Fornecimentos aparece no Mercado | novo | Atenção |
| Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L) | novo | Atenção |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/produtos` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/fornecimentos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O escopo CARRIER não tem permissão para esta operação. |
| Passou | Busca de produtos trata ou bloqueia SQLi/XSS em query params (sem 500) | SQLi -> 200 \| XSS -> 403 (403 indica bloqueio pelo WAF) |
| Atenção | Toda oferta ativa de Fornecimentos aparece no Mercado | 12 ofertas ativas; ausentes no Mercado: 3d238c7c (unidade kg); 4fa4896a (unidade kg); 9f91de13 (unidade pacote); fb71f150 (unidade pacote). 4 com unidade fora do contrato (KG, TON, UN, CX, L), que o Mercado recusa (issue #61 do Mercado) |
| Atenção | Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L) | 32 produtos; fora do contrato: Arroz branco (pacote); Banana-prata (kg); Cebola amarela (kg); Iogurte natural (pote); Pão de queijo (pacote) |

## Pontos de atenção

- **Toda oferta ativa de Fornecimentos aparece no Mercado:** 12 ofertas ativas; ausentes no Mercado: 3d238c7c (unidade kg); 4fa4896a (unidade kg); 9f91de13 (unidade pacote); fb71f150 (unidade pacote). 4 com unidade fora do contrato (KG, TON, UN, CX, L), que o Mercado recusa (issue #61 do Mercado)
- **Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L):** 32 produtos; fora do contrato: Arroz branco (pacote); Banana-prata (kg); Cebola amarela (kg); Iogurte natural (pote); Pão de queijo (pacote)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).