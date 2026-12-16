# Evolução do QA — Portal B2B — 10/12 a 16/12/2026
<p class='meta'>Gerado em: 2026-12-16 18:07 · Testes automáticos criados e executados pelo Claude (agente de IA) para o grupo de QA</p>

> **Dias sem teste válido da AWS: 11/12, 12/12, 13/12.** A rodada usou o endereço antigo da AWS, que a Infra passou a recusar em 10/12 às 23:37. Foi erro do QA, não dos grupos. Nesses dias só valem os testes do banco, os commits, as issues e os testes manuais das duplas.

> **15/12 foi testado em parte.** O Mac que roda a rodada entrou em repouso às 23:15 e ela só continuou com a AWS já desligada. Valem a saúde da AWS, os logins, as rotas, o banco e os commits; telas, escrita, segurança, duplicidade e isolamento ficaram sem teste.

## Situação por dia
| Grupo | 10/12 | 11/12 | 12/12 | 13/12 | 14/12 | 15/12 | 16/12 |
|---|---|---|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-v'>APROVADO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-v'>APROVADO</span> |
| Compra e Demanda | <span class='st-v'>APROVADO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-v'>APROVADO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-v'>APROVADO</span> |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-v'>APROVADO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-v'>APROVADO</span> |
| Banco de Dados | <span class='st-v'>APROVADO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> | <span class='st-a'>ATENÇÃO</span> |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-c'>SEM TESTE</span> | <span class='st-v'>APROVADO</span> | <span class='st-v'>APROVADO</span> | <span class='st-v'>APROVADO</span> |

## Commits por dia
| Grupo | 10/12 | 11/12 | 12/12 | 13/12 | 14/12 | 15/12 | 16/12 | Soma |
|---|---|---|---|---|---|---|---|---|
| Autenticação | 26 | 0 | 0 | 0 | 11 | 0 | 17 | 54 |
| Fornecimento e Produtos | 4 | 0 | 0 | 0 | 4 | 1 | 2 | 11 |
| Mercado, Negociação e Pedidos | 8 | 1 | 4 | 9 | 2 | 0 | 0 | 24 |
| Compra e Demanda | 4 | 0 | 4 | 5 | 0 | 3 | 2 | 18 |
| Logística/Transporte | 7 | 0 | 0 | 0 | 3 | 1 | 0 | 11 |
| UX/UI | 30 | 3 | 2 | 0 | 11 | 0 | 0 | 46 |
| Banco de Dados | 14 | 0 | 0 | 0 | 4 | 0 | 0 | 18 |
| Infraestrutura | 11 | 1 | 0 | 0 | 1 | 0 | 1 | 14 |
| **Total** | 104 | 5 | 10 | 14 | 36 | 5 | 22 | 196 |

## Testes automáticos por dia
| Resultado | 10/12 | 11/12 | 12/12 | 13/12 | 14/12 | 15/12 | 16/12 |
|---|---|---|---|---|---|---|---|
| Passou | 159 | 24 | 24 | 24 | 161 | 116 | 162 |
| Falhou | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Atenção | 6 | 0 | 0 | 0 | 6 | 2 | 5 |
| Inconclusivo | 1 | 8 | 8 | 8 | 0 | 10 | 0 |
| Não testado | 1 | 0 | 0 | 0 | 7 | 3 | 7 |

## Corrigidos desde 10/12 (testes automáticos): 11
| Grupo | Verificação | Tipo | Desde | Passou em |
|---|---|---|---|---|
| Compra e Demanda | `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | 10/12 |
| Compra e Demanda | `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | 10/12 |
| Compra e Demanda | `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | 10/12 |
| Compra e Demanda | Comprador consegue criar uma demanda | Falhou | 07/12 | 10/12 |
| Infraestrutura | Certificado HTTPS válido | Atenção | 07/12 | 14/12 |
| UX/UI | Tela de entrada carrega todos os arquivos | Atenção | 07/12 | 10/12 |
| UX/UI | Portal mostra dados reais dos microsserviços | Atenção | 07/12 | 14/12 |
| Infraestrutura | Gateway envia cabeçalhos básicos de segurança HTTP | Atenção | 09/12 | 10/12 |
| UX/UI | Tela de Mercado usa a API real | Atenção | 10/12 | 14/12 |
| UX/UI | Tela de Negociações usa a API real | Atenção | 10/12 | 14/12 |
| Fornecimento e Produtos | Toda oferta ativa de Fornecimentos aparece no Mercado | Atenção | 14/12 | 16/12 |

## Outros erros corrigidos no período
| Grupo | Erro | Situação |
|---|---|---|
| Banco de Dados | CA-050: os 9 serviços podiam ler, criar, alterar e apagar todas as tabelas compartilhadas do banco | Corrigido em 10/12 (migration 021, RLS por serviço); 20 de 20 tentativas corretas no banco recriado |
| Grupo de QA | Erro do próprio QA: a rodada automática usava o endereço antigo da AWS, recusado pela Infra desde 10/12 às 23:37, e marcou falhas falsas em 11, 12 e 13/12 | Corrigido em 14/12: testes no domínio oficial, e ambiente bloqueado ou desligado não conta mais como falha |

## Ainda abertos (testes automáticos)
| Grupo | Verificação | Tipo | Desde | Situação | Detalhe |
|---|---|---|---|---|---|
| Autenticação | Proteção contra tentativas repetidas de login (rate limit) | Atenção | 09/12 | Aberto | 6 tentativas seguidas sem 429 (respostas: [401, 401, 401, 401, 401, 401]); conferir política de rate limit. |
| Banco de Dados | Sem tabelas provisórias que copiam dados de outro schema (migrations 011 e 014) | Atenção | 14/12 | Aberto | mercado.produto repete public.produto; mercado.oferta repete public.fornecimento; mercado.demanda repete public.demanda; negociacao.negociacao repete demanda, oferta e pedido; negociacao.oferta_leilao |
| Banco de Dados | Sem índices iguais na mesma tabela | Atenção | 14/12 | Aberto | usuarios.tenant_member: usuarios.ak_tenant_member_id_tenant_id = usuarios.uq_tenant_member_id_tenant_id |
| Fornecimento e Produtos | Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L) | Atenção | 14/12 | Aberto | 37 produtos; fora do contrato: Arroz branco (pacote); Banana-prata (kg); Cebola amarela (kg); Iogurte natural (pote); Pão de queijo (pacote) |
| Compra e Demanda | Demandas iguais em Compra e Demanda e no Mercado | Atenção | 14/12 | Aberto | 37 demandas comparadas; diferentes: ef28b256: 2 pacote na Demanda, 2 KG no Mercado; 225d2506: 2 pote na Demanda, 2 TON no Mercado; mais 3 já canceladas com unidade diferente |

## Ainda abertos (registro de falhas do QA)
| Grupo | ID | Falha | Prioridade |
|---|---|---|---|
| Logística/Transporte | BUG‑LOG‑002 | Violação dos thresholds de latência `p95` sob carga em ambiente local (WSL2 / 3,72 GiB RAM) | — |
| Logística/Transporte | IMP‑INFRA‑001 | Integração local acoplada ao kit compartilhado da Infraestrutura | — |
| UX/UI | F‑07 | O mapa depende de um serviço de internet externo | Baixa |
| UX/UI | F‑08 | Mapa do rastreamento com botões que o leitor de tela não anuncia | Média |
| UX/UI | F‑09 | Login com campos vazios mostra só “E-mail ou senha inválidos” | Baixa |
| UX/UI | F‑16 | Botões de zoom do mapa em inglês | Baixa |
| UX/UI | F‑21 | Arquivo `pedidos-ajustes.patch` solto na raiz e protótipo histórico alterado | Baixa |
| UX/UI | F‑23 | Identificadores técnicos na tela (UUID de empresas, código do pedido diferente entre lista e notificações, `CARRETA_GRANELEIRA`) | Baixa |
| UX/UI | F‑24 | Em 1280 px, a tabela de cargas da transportadora esconde Situação e Ação atrás de rolagem lateral | Média |
| UX/UI | F‑25 | “Sua cotação venceu” é ambíguo (ganhou ou expirou?) | Baixa |
| UX/UI | F‑27 | Produtos do seletor da vitrine que o Mercado não conhece dão erro com “Tentar novamente”; Mercado abre numa vitrine vazia | Média |
| UX/UI | F‑28 | “Preço inicial” do leilão mostra o valor do lote como preço por unidade | Média |
| UX/UI | F‑29 | Textos: “1 transportadoras ativas”; “Comprador ou Fornecedor ou Administrador da empresa ou Suporte”; “2 demanda(s) aberta(s)” | Baixa |
| UX/UI | F‑30 | README do `projeto-final` descreve a demonstração removida; testes do projeto caíram de 109 para 63 sem cobrir as telas reais | Baixa |
| UX/UI | F‑31 | Filtro de categoria mostra a mesma categoria duas vezes quando o catálogo usa grafias diferentes, e cada opção mostra só parte dos produtos | Média |

## Issues dos repositórios por dia
| Grupo | 10/12 | 11/12 | 12/12 | 13/12 | 14/12 | 15/12 | 16/12 |
|---|---|---|---|---|---|---|---|
| Autenticação | 3 abertas, 1 fechadas | 3 abertas, 0 fechadas | 3 abertas, 0 fechadas | 3 abertas, 0 fechadas | 2 abertas, 1 fechadas | 2 abertas, 0 fechadas | 2 abertas, 0 fechadas |
| Fornecimento e Produtos | 4 abertas, 2 fechadas | 4 abertas, 0 fechadas | 5 abertas, 0 fechadas | 5 abertas, 0 fechadas | 2 abertas, 3 fechadas | 2 abertas, 0 fechadas | 2 abertas, 0 fechadas |
| Mercado, Negociação e Pedidos | 9 abertas, 5 fechadas | 8 abertas, 1 fechadas | 9 abertas, 0 fechadas | 4 abertas, 5 fechadas | 3 abertas, 3 fechadas | 0 abertas, 3 fechadas | 0 abertas, 0 fechadas |
| Compra e Demanda | 1 abertas, 4 fechadas | 1 abertas, 0 fechadas | 1 abertas, 0 fechadas | 1 abertas, 0 fechadas | 2 abertas, 0 fechadas | 0 abertas, 2 fechadas | 0 abertas, 0 fechadas |
| Logística/Transporte | 4 abertas, 1 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas | 4 abertas, 1 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas |
| UX/UI | 10 abertas, 2 fechadas | 10 abertas, 0 fechadas | 2 abertas, 8 fechadas | 3 abertas, 0 fechadas | 4 abertas, 3 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas |
| Banco de Dados | 3 abertas, 1 fechadas | 3 abertas, 0 fechadas | 3 abertas, 0 fechadas | 3 abertas, 0 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas | 4 abertas, 0 fechadas |
| Infraestrutura | 1 abertas, 6 fechadas | 1 abertas, 0 fechadas | 1 abertas, 0 fechadas | 0 abertas, 1 fechadas | 1 abertas, 0 fechadas | 1 abertas, 0 fechadas | 1 abertas, 0 fechadas |

## Como ler
- **SEM TESTE** não é aprovação nem reprovação: não houve teste automático válido no dia.
- Um erro só conta como corrigido quando o mesmo teste passa depois. Sem novo teste, continua aberto.
- Issues incluem dúvidas e pendências entre grupos, não só erros.
- Detalhes de cada dia: pasta `relatorios-diarios/AAAA-MM-DD/`.