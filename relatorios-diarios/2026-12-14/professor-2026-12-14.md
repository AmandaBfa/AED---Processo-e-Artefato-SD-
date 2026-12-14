# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 14/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 14/12/2026 (segunda-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente da AWS e o banco recriado do zero. 9 de 9 microsserviços responderam a chamadas com login. Os 8 grupos fizeram **1 commit** na branch principal. Das **159 verificações**, 155 passaram, 1 falhou, 1 pedem atenção e 2 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 0 | 31 | 0 |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 1 | 17 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 0 | 24 | 0 |
| Compra e Demanda | <span class='st-v'>APROVADO</span> | 0 | 9 | 0 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 0 | 24 | 0 |
| UX/UI | <span class='st-r'>RECUSADO</span> | 0 | 14 | 1 |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 0 | 25 | 0 |
| Infraestrutura | <span class='st-v'>APROVADO</span> | 0 | 11 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou; SEM TESTE quando não houve teste automático válido no dia.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Passou |
| Mensageria Redpanda (Kafka) | Passou |
| Microsserviços respondendo com login | 9 de 9 |
| Login com as contas de teste | 4 de 4 |
| Troca de empresa e perfil | 7 de 7 |
| Gravar dados de negócio (criar demanda) | Passou |
| Login pelo portal web | 4 de 4 contas |
| Portal web mostra dados das APIs | Sim |

## 4. Principais falhas encontradas
**UX/UI** (1):

- Telas sem valores quebrados (NaN, undefined): /mercado/negociacoes (vendedor): NaN/NaN/NaN, NaN:NaN; /mercado/negociacoes (comprador): NaN/NaN/NaN, NaN:NaN; /mercado/produtos/6024d273-e1fb-4e05-b8b9-27110b9812ec/ofertas (comprador): NaN,NaN

## 5. Evolução
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 104 | 159 | 0 | 6 | 2 | 5 <span class='st-v'>APROVADO</span> · 3 <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 5 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 12/12 | 10 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 13/12 | 14 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 14/12 | 1 | 155 | 1 | 1 | 2 | 6 <span class='st-v'>APROVADO</span> · 1 <span class='st-a'>ATENÇÃO</span> · 1 <span class='st-r'>RECUSADO</span> |

Em relação ao último teste válido de cada item:

- Corrigido: **4** — Certificado HTTPS válido; Portal mostra dados reais dos microsserviços; Tela de Mercado usa a API real; Tela de Negociações usa a API real
- Quebrou: **0**
- Verificações novas: **3**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 3 | 0 |
| Fornecimento e Produtos | 0 | 0 | — | 2 | 3 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 4 | 0 |
| Compra e Demanda | 0 | 4 | — | 1 | 0 |
| Logística/Transporte | 0 | 16 | 2 / 6 | 4 | 0 |
| UX/UI | 1 | 4 | 14 / 16 | 4 | 0 |
| Banco de Dados | 0 | 0 | 0 / 1 | 3 | 0 |
| Infraestrutura | 0 | 2 | — | 0 | 0 |

### Erros graves em aberto
| Grupo | Erro | Situação |
|---|---|---|
| UX/UI | F-26: O Mercado lê campos com nomes diferentes dos da API real: preço “R$ NaN,NaN” na vitrine e datas “NaN/NaN/NaN” nas negociações do Mercado | Nova, aberta |
| UX/UI | Telas sem valores quebrados (NaN, undefined) | Aberto |

### Erros do próprio QA já corrigidos
| Grupo | Erro | Situação |
|---|---|---|
| Grupo de QA | Erro do próprio QA: a rodada automática usava o endereço antigo da AWS, recusado pela Infra desde 10/12 às 23:37, e marcou falhas falsas em 11, 12 e 13/12 | Corrigido em 14/12: testes no domínio oficial, e ambiente bloqueado ou desligado não conta mais como falha |

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 0 | 26f2fe5 |
| Fornecimento e Produtos | 1 | 398ecf3 |
| Mercado, Negociação e Pedidos | 0 | 3ca1fff |
| Compra e Demanda | 0 | c86753d |
| Logística/Transporte | 0 | 1bcbf7d |
| UX/UI | 0 | d15b935 |
| Banco de Dados | 0 | 23bbfac |
| Infraestrutura | 0 | f0e866e |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure><figure><img src='evidencias/valor-invalido-vendedor-mercado-2.png'><figcaption>VALOR QUEBRADO: /mercado/negociacoes</figcaption></figure><figure><img src='evidencias/valor-invalido-comprador-mercado-7.png'><figcaption>VALOR QUEBRADO: /mercado/negociacoes</figcaption></figure><figure><img src='evidencias/valor-invalido-comprador-mercado-10.png'><figcaption>VALOR QUEBRADO: /mercado/produtos/6024d273-e1fb-4e05-b8b</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 10:06:24 | CRIADO | demanda | 2db91b68-a199-4c3a-aaef-2ffb50da59b0 | comprador | POST /api/v1/demandas |  |
| 10:06:24 | CANCELADO | demanda | 2db91b68-a199-4c3a-aaef-2ffb50da59b0 | comprador | DELETE /api/v1/demandas/2db91b68-a199-4c3a-aaef-2ffb50da59b0 | O serviço não apaga: muda o status para CANCELADA. |

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.