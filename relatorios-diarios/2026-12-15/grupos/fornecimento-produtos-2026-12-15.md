# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 15/12/2026 (terça-feira) · Gerado em: 2026-12-16 18:07 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **16**. 15 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 19 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 4 | 17 | 0 | 2 | 0 | <span class='st-a'>ATENÇÃO</span> |
| 15/12 | 1 | 15 | 0 | 0 | 1 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Toda oferta ativa de Fornecimentos aparece no Mercado | Atenção | 14/12 | Aberto em 14/12; sem novo teste desde então |
| Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L) | Atenção | 14/12 | Aberto em 14/12; sem novo teste desde então |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #72 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | Aberta |
| #12 | Kit de infraestrutura: correções e ajustes a pedir ao grupo de Infraestrutura | 26/10 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 16:01 | `58cbd07` | gvicentte | docs: alinha workflows (BDSD 6a12674), specs, relatorio e apresentacao |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `/api/v1/produtos` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/fornecimentos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 8 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/produtos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Inconclusivo | `GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | ReadTimeout: The read operation timed out |
| Passou | `GET /api/v1/produtos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 8 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 8 registro(s). |
| Passou | `GET /api/v1/produtos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O escopo CARRIER não tem permissão para esta operação. |

## Pontos de atenção

- **`GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER):** ReadTimeout: The read operation timed out

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).