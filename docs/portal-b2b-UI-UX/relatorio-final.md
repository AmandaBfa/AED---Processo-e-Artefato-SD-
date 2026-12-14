# Status Report — Testes do Frontend (Portal B2B UX/UI)

**Grupo:** Testes / QA · **Entrega testada:** frontend do Portal B2B (grupo de UX/UI) · **Reteste:** 13/12/2026, sobre os 10 commits de 10/12 (20h08) a 12/12 (`4816845` a `d15b935`) · **Teste manual no site oficial:** 13/12/2026, com as 4 contas · **Rodadas anteriores:** 29/11, 06/12, 07/12, 08/12 (AWS) e 10/12 (site oficial)

**Responsável pela auditoria:** Lavínia Maria Moreira Silva

**Endereço avaliado:** https://portal-b2b.printf-pedro.com.br (site oficial, publica o commit `d15b935`, com todos os repasses ligados: Identity, Logística, Demandas, Pedidos, Produtos, Fornecimentos, Mercado e Negociação). O endereço do ALB na AWS foi recusado pelo navegador por certificado de outro nome; o site oficial aponta para o mesmo ambiente.

Versão em PDF: [`status-report-testes-frontend.pdf`](status-report-testes-frontend.pdf) · Análise dos commits: [`analise-commits-10-a-12-12.md`](analise-commits-10-a-12-12.md) · Teste no site oficial: [`teste-manual-site-oficial-13-12.md`](teste-manual-site-oficial-13-12.md)

## 1. Resumo

| Item | Status | Situação |
|---|---|---|
| **Status geral** | 🟡 AMARELO | Todo o portal usa dados reais: o modo demonstração e a faixa de “dados fictícios” saíram (F-12 e F-19 corrigidas). Mas o Mercado, ligado à API real em 11/12, mostra preço “R$ NaN,NaN” e datas “NaN” (F-26, alta), além de erros em produtos que o Mercado não conhece (F-27) e no preço inicial do leilão (F-28) |
| Teste manual no site oficial | 🟡 AMARELO | 35 passos com as 4 contas: 20 OK, 9 OK com observação, 5 falharam (F-09, F-26, F-27 e F-28) e 1 a confirmar (comprador pode editar e excluir produtos do catálogo) |
| Dados fictícios | 🟢 VERDE | Nenhum. Mercado e Negociações passaram aos serviços reais; NG-2048, FR-1084 e PD-4578 foram removidas |
| Novidades de 11 e 12/12 | 🟡 AMARELO | Casos N13: 6 de 10. Passam login no servidor, faixa removida, menu por perfil, rotas antigas removidas, troca de escopo e 320 px; falham os 4 casos do Mercado |
| Troca de escopo (novo) | 🟢 VERDE | O administrador troca de papel pelo menu da conta, sem novo login, e o papel continua depois de recarregar |
| Celular em 320 px | 🟢 VERDE | 13 telas sem rolagem lateral (F-15 corrigida) |
| Login | 🟢 VERDE | As 4 contas entram e saem; `next` funciona; sem sessão, os arquivos internos respondem 401. Continua a F-09 (campos vazios) |
| Qualidade do produto (66 critérios) | ⚪ NÃO MEDIDA | Os roteiros dependem do modo demo, removido de vez em `d15b935`. Última medição: 99,2% em 07/12 |

**Pendências para a apresentação:** Mercado com NaN (F-26), produtos sem Mercado (F-27), preço inicial do leilão (F-28), filtro de categoria (F-22), tabela de cargas (F-24), textos técnicos e ambíguos (F-23, F-25 e F-29), acessibilidade e idioma do mapa (F-08 e F-16), mapa dependente de internet externa (F-07) e login com campos vazios (F-09).

**Pendências internas:** README e testes do projeto desatualizados (F-30); roteiros do QA que dependiam do modo demo precisam ser refeitos com serviços simulados.

## 2. Indicadores

| Conformidade | Passos no site oficial | Contas testadas | Falhas novas em 13/12 | Corrigidas ou encerradas em 13/12 | Pendências abertas |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **não medida** (última: 99,2%) | **29 de 35** OK ou OK com observação | **4 de 4** | **5** (F-26 a F-30) | **6** (F-12, F-15 e F-19 corrigidas; F-13, F-14 e F-18 encerradas) | **14** |

| Roteiro | `89ee896` (10/12) | `d15b935` (13/12) |
|---|:---:|:---:|
| Testes do próprio projeto (`npm test`) | 109 de 109 | **63 de 63** (46 testes removidos com os mocks) |
| Novidades de 11 e 12/12 (`npm run novidades-13-12`, novo) | — | **6 de 10** |
| Novidades de 10/12 (`npm run novidades-10-12`) | 3 de 5 | 3 de 5 (N10-03 ficou obsoleto: a faixa saiu) |
| Rastreamento e repasses (`npm run novidades`) | 22 de 23 | 20 de 23 (RTR-14 pela F-08; RTR-01 e RTR-08 obsoletos: FR-1084 removida) |
| Login (`npm run login`) | 8 de 10 | 7 de 10 (LOG-04, LOG-07 e LOG-10 procuram o botão Sair antigo e o modo demo) |
| Regras do professor e Fornecimentos | não executam | não executam (modo demo removido) |
| 66 critérios (`instrumentos-r5-ajustados/`) | não executam | não executam (modo demo removido) |

Os casos que falham por “obsoleto” não são defeitos do produto: verificavam recursos removidos de propósito (faixa, entrega simulada, modo demo).

### Última medição dos 66 critérios (07/12)

| Conformidade | Critérios avaliados | Com nota máxima | Críticos reprovados |
|:---:|:---:|:---:|:---:|
| **99,2%** (meta 85%) | **66** | **65** | **0** |

![Conformidade por área](evidencias/grafico-conformidade-por-area.png)

O único critério abaixo de 1 foi o UX-GLB-10 (nota 0,5), pela F-08. O resultado de cada critério está em [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv), que continua sendo a de 07/12. Com o fim do modo demo, critérios como UX-GLB-04 (sinalização de demonstração) e UX-GLB-12 (coerência de fixtures) deixaram de se aplicar; a próxima medição precisa de critérios revistos para o portal com dados reais.

## 3. Evolução desde a rodada anterior

| Indicador | 29/11 | 06/12 | 07/12 | 10/12 | 13/12 |
|---|---|---|---|---|---|
| Conformidade | 94,7% | 99,2% | 99,2% | não medida | não medida |
| Áreas com dados reais | 0 | 0 | 1 | 8 | **todas** |
| Passos do teste manual OK (com ou sem observação) | — | — | — | 21 de 30 | **29 de 35** |
| Testes do próprio projeto | — | 83 | 83 | 109 | 63 |
| Falhas abertas | 7 | 4 | 5 | 16 | **14** (5 novas, 6 fechadas) |

## 4. Como os testes foram feitos

1. **Critérios.** Os 66 critérios de aceitação do produto, cada um com uma parte principal (A) e uma complementar (B). 13 são críticos. Última medição em 07/12.
2. **Automação.** Cada critério e cada caso complementar é um roteiro executado num navegador real, que clica, preenche e confere o resultado como um usuário faria.
3. **Cobertura.** Quatro tamanhos de tela (computador, tablet, celular e 320 px), teclado, falhas simuladas e verificação automática de acessibilidade (WCAG).
4. **Nota.** 1 quando A e B passam; 0,5 quando só A passa; 0 quando A falha. Um crítico com nota 0 reprova o produto.
5. **Causa raiz.** Cada reprovação foi investigada para separar defeito do produto, problema do teste e requisito desatualizado.
6. **Casos complementares.** 8 casos para as regras do professor, 10 para o login, 23 para as novidades de 06 e 07/12, 5 para as de 10/12 e 10 para as de 11 e 12/12.
7. **Comparação de versões.** Cada roteiro roda na versão anterior e na nova, para separar defeito novo de problema do ambiente de teste.
8. **Site oficial (13/12).** Os arquivos públicos servidos por https://portal-b2b.printf-pedro.com.br foram comparados com o `d15b935` (SHA-256 idêntico). O teste manual percorreu as telas com as quatro contas, conferindo as respostas das APIs de cada tela. Nenhum dado foi gravado nos serviços: os formulários foram testados só com envio vazio. As senhas foram digitadas pela testadora e não aparecem em nenhum documento.
9. **Serviços simulados com formato real (13/12).** Como o modo demo foi removido, o roteiro novo `novidades-13-12.cjs` sobe o frontend com Identity, Produtos, Demandas, Mercado e Negociação simulados, devolvendo respostas no mesmo formato que a API real devolveu no site oficial. Assim os defeitos do Mercado (F-26 a F-28) são reproduzidos sem depender do ambiente publicado.

## 5. Novidades de 10/12 (noite) a 12/12

| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| `4816845` (Eduardo, 10/12) | Título da aba sem “(demo)” | Sem caso |
| `4652fa7` (Eduardo, 10/12) | Menu da conta com “Trocar escopo” e “Sair” | Sim: N13-09 e passos 6, 20 e 34 do site |
| `17d72d7` (Eduardo, 10/12) | Ajustes na integração de Pedidos | Passos 23 e 33 do site |
| `628c1f9` (Eduardo, 10/12) | Menu só com as telas do perfil; tela de “acesso restrito” | Sim: N13-03 e N13-10; F-15 corrigida |
| `0caf4f5` (Eduardo, 11/12) | **Mercado e Negociações nas APIs reais** | Sim: N13-04 a N13-07 e passos 8 a 12, 24 a 26 do site; causa F-26 a F-28 |
| PR #34 (Hugo, 11/12) | Coluna Produto na lista de Pedidos | Passo 23 do site |
| `9190090` (Eduardo, 12/12) | Sem sessão, só os arquivos do login são públicos; novo visual | Sim: N13-01 |
| `d15b935` (Eduardo, 12/12) | **Fim do modo demonstração**: mocks, fixtures, rotas históricas, faixa, busca demonstrativa e E2E removidos | Sim: N13-02 e N13-08; F-12 e F-19 corrigidas; F-13, F-14 e F-18 encerradas |

Detalhes de cada commit em [`analise-commits-10-a-12-12.md`](analise-commits-10-a-12-12.md). Os casos N13 estão em [`testes/novidades-13-12.cjs`](testes/novidades-13-12.cjs).

| Caso | O que verifica | `d15b935` |
|---|---|---|
| N13-01 | Sem sessão: página vai para `/login`, arquivos internos e `fixtures.json` respondem 401 | Passou |
| N13-02 | Faixa “dados fictícios” saiu do portal (F-12 e F-19) | Passou |
| N13-03 | Menu mostra só as telas do perfil | Passou |
| N13-04 | Vitrine mostra o preço da oferta | **Falhou (F-26)**: “R$ NaN,NaN / kg” |
| N13-05 | Lista “Negociações do Mercado” mostra a data | **Falhou (F-26)**: “NaN/NaN/NaN NaN:NaN” |
| N13-06 | Formação do leilão: início, fim e preço inicial | **Falhou (F-26 e F-28)** |
| N13-07 | Produto que o Mercado não conhece não leva a erro com “Tentar novamente” | **Falhou (F-27)** |
| N13-08 | NG-2048, FR-1084 e PD-4578 respondem página não encontrada | Passou |
| N13-09 | Trocar escopo pelo menu da conta, sem novo login, e manter depois de recarregar | Passou |
| N13-10 | Tela de acesso restrito cabe em 320 px (F-15) | Passou |

<div class="bloco">
<p><b>F-26: preço “NaN” na vitrine do Mercado</b></p>
<p align="center"><img src="evidencias/site-13-12-comprador-mercado-preco-nan.jpg" alt="F-26: preço NaN na vitrine" width="90%"></p>
<p><i>A API do Mercado manda o preço no campo <code>preco</code> (45); a tela lê <code>precoUnitario</code>, que não existe, e mostra “R$ NaN,NaN / kg”.</i></p>
</div>
<div class="bloco">
<p><b>F-26 e F-28: formação do leilão</b></p>
<p align="center"><img src="evidencias/site-13-12-vendedor-mercado-leilao-nan-preco-por-kg.jpg" alt="F-26 e F-28 na formação do leilão" width="90%"></p>
<p><i>Início e Fim com “NaN”; “Preço inicial R$ 4.500,00 / kg” num lote de 100 kg a R$ 45,00/kg.</i></p>
</div>
<div class="bloco">
<p><b>F-26: datas “NaN” nas Negociações do Mercado</b></p>
<p align="center"><img src="evidencias/site-13-12-vendedor-mercado-negociacoes-data-nan.jpg" alt="F-26: datas NaN" width="90%"></p>
</div>
<div class="bloco">
<p><b>F-27: produto do catálogo que o Mercado não conhece</b></p>
<p align="center"><img src="evidencias/site-13-12-comprador-mercado-produto-nao-encontrado.jpg" alt="F-27: produto não encontrado" width="90%"></p>
<p><i>O seletor oferece o produto, mas o serviço de Mercado responde 404; “Tentar novamente” repete o erro.</i></p>
</div>

## 6. Teste manual no site oficial (13/12)

Feito no navegador do app Claude, com as quatro contas, sobre o `d15b935`. Roteiro completo, com os 35 passos e as evidências, em [`teste-manual-site-oficial-13-12.md`](teste-manual-site-oficial-13-12.md).

| Área | Resultado |
|---|---|
| Login, contexto, `next` e Sair | Passou, com observação (F-09) |
| Menu da conta e troca de escopo (administrador) | Passou: troca sem novo login, mantida ao recarregar |
| Menu por perfil e telas de “acesso restrito” | Passou, com observação (F-29) |
| Faixa de “dados fictícios” | Passou: removida (F-12 e F-19 corrigidas) |
| Visão geral, Demandas, Nova demanda e Produtos | Passou, com observação (F-22 e F-23); comprador com “Editar” e “Excluir” no catálogo a confirmar |
| Mercado (vitrine, mercado do fornecedor, negociações do Mercado) | <strong>Falhou (F-26, F-27 e F-28)</strong> |
| Negociações (lista e detalhe do leilão) | Passou: dados reais coerentes |
| Fornecimentos (vendedor e administrador) | Passou |
| Pedidos (comprador, vendedor e administrador) | Passou, com observação (F-23) |
| Fretes do comprador e transportadora | Passou, com observação (F-23, F-24, F-25 e F-29) |
| Formulários vazios (nova demanda e novo fornecimento) | Passou: mensagens por campo e nada enviado |
| Celular em 320 px | Passou: 13 telas sem rolagem lateral (F-15 corrigida) |
| Rotas antigas NG-2048, FR-1084 e PD-4578 | Passou: “Página não encontrada” |
| Mapa do rastreamento | Não visto: sem entrega real em andamento |

<div class="bloco">
<p><b>Troca de escopo pelo menu da conta (administrador)</b></p>
<table class="prints"><tr><td width="50%"><b>Escopos disponíveis</b><br><img src="evidencias/site-13-12-admin-trocar-escopo-lista.jpg" alt="Lista de escopos" width="100%"></td><td width="50%"><b>Depois da troca</b><br><img src="evidencias/site-13-12-admin-escopo-trocado-comprador.jpg" alt="Escopo trocado para Comprador" width="100%"></td></tr></table>
</div>
<div class="bloco">
<p><b>Visão geral com dados reais e sem a faixa de aviso</b></p>
<p align="center"><img src="evidencias/site-13-12-comprador-visao-geral.jpg" alt="Visão geral do comprador" width="90%"></p>
</div>

## 7. Dados por tela

Confirmado no site oficial em 13/12, conferindo as respostas das APIs de cada tela.

| Tela | Dados | Real? |
|---|---|---|
| Visão geral | Demandas, Negociação, Pedidos e Logística | **Sim** |
| Produtos | Serviço de Produtos (27 produtos) | **Sim** |
| Fornecimentos | Serviço de Fornecimentos (21 ofertas da Matriz) | **Sim** |
| Demandas e Nova demanda | Serviço de Demandas | **Sim** |
| Mercado | Serviço de Mercado (desde `0caf4f5`), com F-26 e F-27 | **Sim** |
| Negociações | Serviço de Negociação (desde `0caf4f5`) | **Sim** |
| Pedidos | Serviço de Pedidos | **Sim** |
| Entregas, cotações, ranking, solicitações de frete e frota | Módulos do grupo 5 | **Sim** |
| Sino de notificações | Módulo de Logística | **Sim** |
| NG-2048, FR-1084 e PD-4578 | Removidas em `d15b935` | — |

Observação para a apresentação: o catálogo e as listas têm dados de teste de outros grupos (“QA-Kayky Corrida 37f0”, “Fumaca Leite UHT Editado d22753”, “Soja E2E Pedidos 1210132454”).

## 8. Login

| Caso | O que verifica | 07/12 | 10/12 | 13/12 (`d15b935`) |
|---|---|---|---|---|
| LOG-01 | Sem sessão, só a tela de acesso aparece, com labels e foco no e-mail | Passou | Passou | Passou |
| LOG-02 | Senha errada mostra mensagem e permite tentar de novo | Passou | Passou | Passou |
| LOG-03 | Campos vazios não entram no portal | Passou (F-09) | Passou (F-09) | Passou (F-09) |
| LOG-04 | Conta com um papel entra no perfil certo, com botão Sair | Passou | Erro no roteiro | Erro no roteiro: o Sair agora fica no menu da conta |
| LOG-05 | Conta com vários vínculos escolhe empresa e papel; administrador acessa Fornecimentos | Passou | Passou | Passou |
| LOG-06 | Papel sem tela no portal é recusado com mensagem clara | Passou | Passou | Passou |
| LOG-07 | Sair encerra a sessão | Passou | Passou | Erro no roteiro: o Sair agora fica no menu da conta |
| LOG-08 | Sessão continua ao recarregar a página | Passou | Passou | Passou |
| LOG-09 | Identity-Service fora do ar mostra aviso | Passou | Passou | Passou |
| LOG-10 | Sem login configurado, o portal segue em modo demonstração | Passou | Erro no roteiro | Obsoleto: o modo demonstração não existe mais |

No site oficial, o que LOG-04 e LOG-07 verificam foi conferido à mão em 13/12: vendedor e transportador entram direto no seu papel, e “Sair” no menu da conta volta à tela de acesso.

## 9. Rodada de 10/12: novidades daquele dia

Mantido como registro. A faixa de aviso (N10-03) e o gancho do demo (N10-05) deixaram de existir em `d15b935`.

| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| PR #23 (`4176636` a `5f8b5e1`) | Fretes do grupo 5: solicitações e cotação da transportadora, comparação e escolha do frete, sino de notificações, link do pedido para a entrega, ocorrências e PDFs no rastreio, ranking e frota | Sim: N10-01 e passos 8, 18, 23 a 25 do site |
| PR #25 (`e061e11`, `64e4cb8`) | Primeiro acesso troca a senha temporária; política com letras acentuadas | Sim: precisa de casos novos (as contas de teste não têm senha temporária) |
| PR #26 (`4600f1d`, `430e8d3`) | Login no servidor (302 para `/login`) e fim do fallback para o modo demo | Sim: LOG-01 a LOG-09 e passos 1 a 6 e 30 do site |
| PR #28 (`192feaa`) | Pedidos no pedidos-service real | Sim: passos 15 a 17 e 22 do site |
| PR #29 (`a6a8bcf`) | Transportadoras no próprio endereço e frota paginada | Sim: passos 23 a 25 do site |
| `48000cd` (Eduardo) | Remove o seletor de perfil e o painel “Controles do demo”; apaga junto o sino | Sim: N10-02 e N10-05; causa F-17 e F-18 |
| `86477f0` (Eduardo) | Devolve o sino; tela nova de Produtos e Fornecimentos com os serviços reais (issue #30); validações novas | Sim: N10-01 e passos 11, 12 e 19 a 21 do site; F-17 corrigida |
| `abe07ab` (Eduardo) | Sem `IDENTITY_BASE_URL`, o servidor usa o Identity da AWS por padrão | Sem efeito nas telas |
| `89ee896` (Eduardo) | Demandas (lista, detalhe, cancelar e Nova demanda) e Visão geral nas APIs reais (issue #31) | Sim: N10-04 e passos 31 a 35 do site; F-20 corrigida |

Detalhes de cada commit em [`analise-commits-10-12.md`](analise-commits-10-12.md). Os casos N10 rodam localmente, com Identity-Service e Logística simulados ([`testes/novidades-10-12.cjs`](testes/novidades-10-12.cjs)).

| Caso | O que verifica | `080ffc7` | `48000cd` | `86477f0` | `89ee896` |
|---|---|---|---|---|---|
| N10-01 | Sino de notificações reais visível para o comprador, com contador de não lidas | Passou | **Falhou (F-17)** | Passou | Passou |
| N10-02 | Com login real, cabeçalho sem seletor de perfil e sem “Controles do demo” | Falhou | Passou | Passou | Passou |
| N10-03 | Faixa de aviso coerente com a tela de Entregas, que lê o grupo 5 | **Falhou (F-12)** | **Falhou (F-19)** | **Falhou (F-19)** | **Falhou (F-19)** |
| N10-04 | Nova demanda publica pelo repasse `/api/demandas` (inspeção de código) | **Falhou (F-20)** | **Falhou (F-20)** | **Falhou (F-20)** | Passou |
| N10-05 | Gancho de automação `window.portalDemo` disponível para os roteiros | Passou | **Falhou (F-18)** | **Falhou (F-18)** | **Falhou (F-18)** |

<div class="bloco">
<p><b>F-17: o sino de notificações sumiu</b></p>
<table class="prints"><tr><td width="100%"><b>Antes (`080ffc7`)</b><br><img src="evidencias/F-17-sino-antes-080ffc7.png" alt="F-17 antes: sino com 2 notificações" width="100%"></td></tr>
<tr><td><b>Depois (`48000cd`)</b><br><img src="evidencias/F-17-sino-depois-48000cd.png" alt="F-17 depois: sem o sino" width="100%"></td></tr></table>
<p><i>Antes, o sino mostrava 2 notificações não lidas do módulo de Logística. Depois do último commit, saíram o seletor e os controles do demo (esperado), mas também o sino (não esperado).</i></p>
</div>

## 10. Rodada de 10/12: teste manual no site oficial

Mantido como registro. Em 13/12 o teste foi refeito (seção 6): F-15 e F-19 foram corrigidas, e F-13 deixou de existir com a remoção de NG-2048.

Feito no navegador do app Claude, com as quatro contas, sobre o `86477f0` (passos 1 a 30) e, no reteste das 20h, sobre o `89ee896` com a conta de comprador (passos 31 a 35). Roteiro completo, com os 35 passos e as evidências, em [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md).

| Área | Resultado |
|---|---|
| Login, contexto, sessão, Sair e `next` | Passou, com observação (F-09) |
| Cabeçalho e sino | Passou (F-17 corrigida) |
| Visão geral, Demandas e Nova demanda (reteste das 20h, `89ee896`) | Passou: dados reais e formulário vazio barrado (F-20 corrigida) |
| Faixa de aviso | <strong>Falhou (F-19)</strong> |
| Produtos e Fornecimentos (vendedor e administrador) | Passou, com observação (F-22) |
| Pedidos (comprador, vendedor e administrador) | Passou, com observação (F-23) |
| Fretes do comprador (entregas, cotações e ranking) | Passou. O erro 500 da Logística de 08/12 não se repetiu |
| Transportadora (solicitações, carga e frota) | Passou, com observação (F-23, F-24 e F-25). Primeira vez no ambiente publicado |
| Formulários vazios (novo fornecimento e novo motorista) | Passou: mensagens por campo e nada enviado |
| Negociação NG-2048 e mapa de FR-1084 | <strong>Falhou (F-13 e F-16)</strong> |
| Celular em 320 px | <strong>Falhou (F-15)</strong> na tela de troca de perfil; Produtos sem rolagem |
| Falhas simuladas | Não executável (F-18) |

<div class="bloco">
<p><b>Transportadora: cargas reais no site oficial</b></p>
<p align="center"><img src="evidencias/site-transportador-solicitacoes.jpg" alt="Solicitações de frete com carga real" width="90%"></p>
<p><i>A tela avisa que a cotação enviada é real, logo abaixo da faixa que diz “Nenhuma transação, envio”. As colunas Situação e Ação ficam escondidas na rolagem da tabela (F-24).</i></p>
</div>
<div class="bloco">
<p><b>Vendedor: notificações reais no sino</b></p>
<p align="center"><img src="evidencias/site-sino-vendedor-notificacoes-reais.jpg" alt="Sino com notificações reais" width="90%"></p>
<p><i>As notificações citam o pedido pelo identificador completo, que não bate com o código curto da lista de pedidos (F-23).</i></p>
</div>

## 11. Validação no endereço público com login (06/12)


Feita em 06/12, sobre a versão `2273610`, e não repetida em 07/12. Endereço https://portal-b2b-ui-ux-public.vercel.app/, entrando com as contas de demonstração do Identity-Service.

| Caso | O que verifica | Resultado |
|---|---|---|
| VP-01 | Sem sessão, o endereço abre só na tela de acesso | Passou |
| VP-02 | Conta com vários vínculos escolhe empresa e papel | Passou, com observação (F-11) |
| VP-03 | Fornecedor: perfil travado, botão Sair, sessão protegida (o navegador não expõe o token) | Passou |
| VP-04 | Fornecedor: oferta com preço zero aparece como “Fora da vitrine” e entra no KPI “Ofertas sem preço” | Passou |
| VP-05 | Fornecedor: telas de outros papéis bloqueadas com mensagem orientando a sair e entrar com outro contexto | Passou |
| VP-06 | Comprador: painel, nova demanda (rascunho não publica), negociação, pedidos e rastreamento com mapa | Passou, com observação (F-08 confirmada) |
| VP-07 | Administrador: “Fornecimentos da empresa”, novo fornecimento e alteração para preço zero; Pedidos só para visualização | Passou |
| VP-08 | Recarregar a página mantém a sessão | Passou |
| VP-09 | Sair encerra a sessão e volta à tela de acesso | Passou |
| VP-10 | Entrar com campos vazios | Passou, com observação (F-09) |
| VP-11 | Transportadora: solicitações, cotação e rastreamento | Não executado no Vercel (aprovado localmente) |

Observação: ao recarregar a página, os dados de demonstração voltam ao estado inicial. É o comportamento esperado do protótipo, que guarda os dados só na memória da página.

## 12. Novidades de 06 e 07/12


| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| `5fce950` | Publicação do frontend na AWS com Nginx | Substituído pelo `2135635` |
| `8352bb4` | Rastreamento real com a API de Logística (grupo 5): telas `/fretes/entregas` e `/fretes/entregas/{id}` | Sim: casos RTR |
| `2135635` | Na AWS, o servidor Node substitui o Nginx; endereços de saúde, endereço malformado e segredo de sessão obrigatório | Sim: casos SRV |
| `3c5faf7` | Repasse autenticado `/api/demandas` para o serviço de Demandas (sem tela nova) | Sim: casos RPD |

Os casos rodam localmente, com Identity-Service, Logística e Demandas simulados ([`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs)). Nesta rodada automática, a integração com os serviços reais não foi testada; o teste manual na AWS está na seção 10. Os testes do próprio projeto de UX/UI (`npm test`) passavam: 83 de 83.

**Reexecução em 10/12, sobre `48000cd` e `86477f0`:** 22 de 23 nas duas, o mesmo resultado (RTR-14 continua falhando pela F-08). **Reexecução em 13/12, sobre `d15b935`:** 20 de 23; RTR-14 falha pela F-08, e RTR-01 e RTR-08 ficaram obsoletos (esperam a entrega simulada FR-1084, removida).

| Caso | O que verifica | Resultado |
|---|---|---|
| RTR-01 | Sem a API de Logística, o menu Fretes segue levando à entrega simulada FR-1084 | Passou |
| RTR-02 | Com a API, o menu Fretes abre a lista de entregas | Passou |
| RTR-03 | Lista sem entregas mostra estado vazio | Passou |
| RTR-04 | Detalhe mostra status, progresso, eventos, mapa, carga e motorista | Passou, com observação (F-12) |
| RTR-05 | Só a entrega concluída mostra 100%, e a consulta para | Passou |
| RTR-06 | Consulta a cada 5 s, ou 2 s com o relógio acelerado | Passou |
| RTR-07 | API caindo no meio: mantém a última leitura, avisa e se recupera | Passou |
| RTR-08 | Falha na primeira leitura mostra erro e permite tentar de novo | Passou |
| RTR-09 | Entrega inexistente mostra mensagem própria | Passou |
| RTR-10 | Token fora do navegador; só leitura e só as rotas previstas | Passou |
| RTR-11 | Fornecedor não vê as entregas do Comprador | Passou |
| RTR-12 | Lista e detalhe sem rolagem lateral em 320 px | Passou |
| RTR-13 | Lista de entregas sem violações de acessibilidade | Passou |
| RTR-14 | Detalhe da entrega sem violações de acessibilidade | **Falhou (F-08)** |
| RPD-01 | Sem sessão, o repasse responde 401 | Passou |
| RPD-02 | Listagem repassa só `page`, `size` e `sort` | Passou |
| RPD-03 | Criação devolve 201 com o endereço do próprio portal | Passou |
| RPD-04 | Consulta e exclusão por identificador | Passou |
| RPD-05 | Métodos e caminhos fora da lista não chegam ao serviço | Passou |
| RPD-06 | Corpo acima de 8 KB é recusado | Passou |
| SRV-01 | Endereços de saúde respondem 200 | Passou |
| SRV-02 | Endereço malformado responde 400 e o servidor continua no ar | Passou |
| SRV-03 | Em produção, sem segredo de sessão o login é recusado | Passou |

### Prints das novidades

Capturados em 07/12 com o frontend rodando localmente (commit `b0e76c0`) e serviços simulados. O fundo do mapa aparece em branco porque o ambiente de teste não tem internet.

<div class="bloco">
<p><b>RTR-02: lista de entregas</b></p>
<p align="center"><img src="evidencias/print-RTR-02.png" alt="RTR-02: lista de entregas" width="80%"></p>
<p><i>O menu Fretes abre a lista com rota, status e progresso.</i></p>
</div>
<div class="bloco">
<p><b>RTR-04: acompanhamento da entrega</b></p>
<p align="center"><img src="evidencias/print-RTR-04.png" alt="RTR-04: acompanhamento da entrega" width="80%"></p>
<p><i>Status, progresso, eventos e mapa da viagem.</i></p>
</div>
<div class="bloco">
<p><b>RTR-07: API fora do ar no meio do acompanhamento</b></p>
<p align="center"><img src="evidencias/print-RTR-07.png" alt="RTR-07: API fora do ar no meio do acompanhamento" width="80%"></p>
<p><i>A tela avisa a falha e mantém a última leitura.</i></p>
</div>

## 13. Teste manual na AWS (08/12)


Mantido como registro. Em 10/12 o teste manual foi refeito no site oficial (seção 10). Os passos de erros simulados abaixo não podem mais ser refeitos, porque o painel “Controles do demo” saiu da tela (F-18).

Feito no Edge, com as contas de comprador e administrador. Roteiro completo, com os 28 passos e as evidências, em [`teste-manual-aws-08-12.md`](teste-manual-aws-08-12.md).

| Área | Resultado |
|---|---|
| Login, sessão e navegação | Passou, com observação (F-09) |
| Formulários de demanda, negociação, pedido e ocorrência | Passou, com observação (F-13) |
| Erros simulados (leitura, listas vazias, envio, mapa) | Passou, com observação (F-14) |
| Celular em 320 px | <strong>Falhou (F-15)</strong> |
| Tablet em 768 px e teclado | Passou, com observação (F-08) |
| Fornecimentos com o administrador | Passou |
| Fornecimentos com o vendedor | Não executado: senha da conta com problema |
| Transportadora | Não executado: sem conta com o papel |
| Entregas reais (Logística) | <strong>Falhou na integração: o serviço respondeu 500</strong>; a tela tratou o erro |

<div class="bloco">
<p><b>F-13: selo cortado</b></p>
<p align="center"><img src="evidencias/aws-F-13-selo-cortado.png" alt="F-13: selo cortado" width="90%"></p>
</div>
<div class="bloco">
<p><b>F-14: erro de concordância</b></p>
<p align="center"><img src="evidencias/aws-F-14-falha-de-envio.png" alt="F-14: erro de concordância" width="80%"></p>
</div>
<div class="bloco">
<p><b>F-15: rolagem lateral em 320 px</b></p>
<p align="center"><img src="evidencias/aws-F-15-320-rolagem-lateral.png" alt="F-15: rolagem lateral em 320 px" width="55%"></p>
</div>
<div class="bloco">
<p><b>F-08 e F-16: foco dentro do mapa e zoom em inglês</b></p>
<p align="center"><img src="evidencias/aws-F-08-F-16-zoom-do-mapa.png" alt="F-08 e F-16" width="80%"></p>
</div>
<div class="bloco">
<p><b>Entregas reais na AWS (F-12 e erro da Logística)</b></p>
<p align="center"><img src="evidencias/aws-fretes-erro-logistica.png" alt="Erro da Logística na AWS" width="100%"></p>
</div>

## 14. Regras novas do professor


| Regra | Resultado |
|---|---|
| O administrador da empresa cadastra e altera ofertas | Atendida: lista “Fornecimentos da empresa” com Novo fornecimento e Alterar |
| Oferta com preço zero sai da vitrine | Atendida: KPI “Ofertas sem preço” e marca “Fora da vitrine” na tabela; vitrine do Mercado não mostra a oferta |
| Qualquer empresa altera ou exclui produto do catálogo | Sem impacto: o frontend não tem tela de produtos |
| Datas dos eventos com milissegundos | Sem impacto: o frontend não lê eventos |

**Reexecução em 10/12:** em `080ffc7`, os 6 casos executáveis passaram de novo. Em `48000cd` e `86477f0`, os 6 dão erro de execução porque o roteiro espera `window.portalDemo` (F-18). No site oficial, o administrador da empresa abre “Fornecimentos da empresa” com Novo fornecimento e Alterar, e a vitrine conta à parte as ofertas zeradas e sem preço. O `86477f0` mudou as validações de Fornecimentos (quantidade inteira, 0 aceito no cadastro), então os casos IMP e UX-FOR precisam ser revistos quando voltarem a rodar.

**13/12:** os casos IMP não rodam mais (dependem do modo demo, removido). No site oficial, o administrador da empresa continua com “Fornecimentos da empresa”, Novo fornecimento e Alterar, e os indicadores separam ofertas zeradas (14) e sem preço (0). A regra “qualquer empresa altera ou exclui produto” agora tem tela: Produtos mostra Editar e Excluir também para o comprador (a confirmar com o grupo de Produtos).

## 15. Situação das falhas

| ID | Falha | Situação |
|---|---|---|
| F-01 a F-06 | Endereço antigo, critérios de Fornecimentos, administrador, contraste, 320 px na negociação, preço zero | Corrigidas (29/11 a 06/12) |
| F-07 | Mapa depende de internet externa | Aberta |
| F-08 | Mapa com botões que o leitor de tela não anuncia | Aberta (RTR-14 falhou de novo em 13/12) |
| F-09 | Login com campos vazios mostra mensagem genérica | Aberta (confirmada em 13/12) |
| F-10 | Endereço público sem conta de teste | Corrigida |
| F-11 | Opções repetidas na escolha de empresa e papel | Não reproduzida desde 08/12 |
| F-12 | Faixa de “dados fictícios” na entrega real | **Corrigida em `d15b935`** |
| F-13 | Selo “Destaque ilustrativo” cortado | Encerrada (tela NG-2048 removida) |
| F-14 | Erro de concordância na falha de envio | Encerrada (função removida) |
| F-15 | Rolagem lateral em 320 px na tela de troca de perfil | **Corrigida em `628c1f9`** |
| F-16 | Zoom do mapa em inglês | Aberta |
| F-17 | Sino de notificações reais apagado | Corrigida em `86477f0` |
| F-18 | Gancho do demo removido; E2E e roteiros do QA sem rodar | Encerrada (modo demo removido de vez) |
| F-19 | Faixa diz “Nenhuma transação, envio” em telas reais | **Corrigida em `d15b935`** |
| F-20 | Nova demanda fora do demanda-service | Corrigida em `89ee896` |
| F-21 | `pedidos-ajustes.patch` solto na raiz | Aberta, baixa |
| F-22 | Filtro de categoria sem as categorias reais | Aberta, média |
| F-23 | Identificadores técnicos na tela | Aberta, baixa |
| F-24 | Tabela de cargas esconde Situação e Ação em 1280 px | Aberta, média |
| F-25 | “Sua cotação venceu” é ambíguo | Aberta, baixa |
| F-26 | Mercado com preço e datas “NaN” (campos com nomes diferentes da API) | **Nova, alta** |
| F-27 | Produtos que o Mercado não conhece dão erro com “Tentar novamente” | **Nova, média** |
| F-28 | Preço inicial do leilão mostrado por unidade | **Nova, média** |
| F-29 | Textos: plural e lista de perfis | **Nova, baixa** |
| F-30 | README e testes do projeto desatualizados | **Nova, baixa** |

Descrição completa de cada falha em [`registro-de-falhas.md`](registro-de-falhas.md).

### Falhas em aberto

<div class="bloco">
<p><b>F-08: o teclado entra no mapa</b></p>
<p align="center"><img src="evidencias/print-F-08.png" alt="F-08: o teclado entra no mapa" width="55%"></p>
<p><i>O foco (contorno azul no botão +) está dentro de um elemento marcado como imagem, por isso o leitor de tela não anuncia o botão.</i></p>
</div>
<div class="bloco">
<p><b>F-07: sem o servidor externo, o mapa não aparece</b></p>
<p align="center"><img src="evidencias/print-F-07.png" alt="F-07: sem o servidor externo, o mapa não aparece" width="60%"></p>
<p><i>Internet externa bloqueada no teste. As informações continuam disponíveis em texto.</i></p>
</div>
<div class="bloco">
<p><b>F-24 e F-25: tabela de cargas da transportadora (13/12)</b></p>
<p align="center"><img src="evidencias/site-13-12-transportador-solicitacoes-F24-F25.jpg" alt="F-24 e F-25" width="90%"></p>
<p><i>Em 1280 px, a coluna Situação aparece cortada (“Sua co…”) e a coluna Ação fica fora da área visível.</i></p>
</div>
<div class="bloco">
<p><b>F-09: login com os campos vazios (13/12)</b></p>
<p align="center"><img src="evidencias/site-13-12-login-campos-vazios.jpg" alt="F-09" width="70%"></p>
</div>

### Corrigidas nesta rodada

<div class="bloco">
<p><b>F-15: 320 px na tela de acesso restrito</b></p>
<table class="prints"><tr><td width="50%"><b>Antes (10/12)</b><br><img src="evidencias/site-F-15-320.jpg" alt="F-15 antes" width="100%"></td><td width="50%"><b>Depois (13/12)</b><br><img src="evidencias/site-13-12-F-15-320-corrigida.jpg" alt="F-15 depois" width="100%"></td></tr></table>
</div>
<div class="bloco">
<p><b>F-19: faixa sobre um pedido real (10/12), removida em 13/12</b></p>
<table class="prints"><tr><td width="100%"><b>Antes (10/12)</b><br><img src="evidencias/site-F-19-pedido-real-com-faixa.jpg" alt="F-19 antes" width="100%"></td></tr>
<tr><td><b>Depois (13/12)</b><br><img src="evidencias/site-13-12-comprador-visao-geral.jpg" alt="F-19 depois" width="100%"></td></tr></table>
</div>

### Falhas corrigidas em rodadas anteriores: antes e depois

<div class="bloco">
<p><b>F-03: administrador em Fornecimentos</b></p>
<table class="prints"><tr><td width="100%"><b>Antes</b><br><img src="evidencias/print-F-03-antes.png" alt="F-03: administrador em Fornecimentos Antes" width="100%"></td></tr>
<tr><td><b>Depois</b><br><img src="evidencias/print-F-03-depois.png" alt="F-03: administrador em Fornecimentos Depois" width="100%"></td></tr></table>
<p><i>O administrador era barrado; agora vê a lista e o botão Novo fornecimento.</i></p>
</div>
<div class="bloco">
<p><b>F-04: contraste do card selecionado</b></p>
<table class="prints"><tr><td width="50%"><b>Antes</b><br><img src="evidencias/F-04-contraste-card-selecionado.png" alt="F-04: contraste do card selecionado Antes" width="100%"></td><td width="50%"><b>Depois</b><br><img src="evidencias/reteste-F-04-contraste-corrigido.png" alt="F-04: contraste do card selecionado Depois" width="100%"></td></tr></table>
<p><i>Contraste medido: de 4,36:1 para 6,63:1 (mínimo 4,5:1).</i></p>
</div>
<div class="bloco">
<p><b>F-05: negociação em celular de 320 px</b></p>
<table class="prints"><tr><td width="50%"><b>Antes</b><br><img src="evidencias/print-F-05-antes.png" alt="F-05: negociação em celular de 320 px Antes" width="100%"></td><td width="50%"><b>Depois</b><br><img src="evidencias/print-F-05-depois.png" alt="F-05: negociação em celular de 320 px Depois" width="100%"></td></tr></table>
<p><i>Antes, o campo de ordenação e os cartões passavam da largura da tela; agora cabem.</i></p>
</div>
<div class="bloco">
<p><b>F-06: oferta com preço zero</b></p>
<table class="prints"><tr><td width="100%"><b>Antes</b><br><img src="evidencias/print-F-06-antes.png" alt="F-06: oferta com preço zero Antes" width="100%"></td></tr>
<tr><td><b>Depois</b><br><img src="evidencias/print-F-06-depois.png" alt="F-06: oferta com preço zero Depois" width="100%"></td></tr></table>
<p><i>Agora há o indicador “Ofertas sem preço” e a marca “Fora da vitrine”.</i></p>
</div>

## 16. Entregas do grupo

| Entrega | Situação | Onde |
|---|---|---|
| Teste manual no site oficial (13/12) | Novo | [`teste-manual-site-oficial-13-12.md`](teste-manual-site-oficial-13-12.md) |
| Análise dos commits de 10/12 (noite) a 12/12 | Novo | [`analise-commits-10-a-12-12.md`](analise-commits-10-a-12-12.md) |
| Testes das novidades de 11 e 12/12 | Novo | [`testes/novidades-13-12.cjs`](testes/novidades-13-12.cjs) |
| Teste manual no site oficial (10/12) | Concluído | [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md) |
| Análise dos commits de 10/12 | Concluída | [`analise-commits-10-12.md`](analise-commits-10-12.md) |
| Testes das novidades de 10/12 | Reexecutados em 13/12 | [`testes/novidades-10-12.cjs`](testes/novidades-10-12.cjs) |
| Testes das novidades de 06 e 07/12 | Reexecutados em 13/12 | [`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs) |
| Testes do login | Reexecutados em 13/12 | [`testes/login-identity.cjs`](testes/login-identity.cjs) |
| Roteiros dos 66 critérios, regras do professor e Fornecimentos | Sem execução: dependem do modo demo removido | [`testes/`](testes/) |
| Matriz de rastreabilidade | Mantida (última medição: 07/12) | [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv) |
| Teste manual na AWS (08/12) | Concluído | [`teste-manual-aws-08-12.md`](teste-manual-aws-08-12.md) |
| Registro de falhas | Atualizado | [`registro-de-falhas.md`](registro-de-falhas.md) |

## 17. Próximos passos

Em ordem de urgência para a reta final.

| # | Ação | Responsável |
|---|---|---|
| 1 | Ler no Mercado os campos que a API real devolve (`preco`, `definidaEm`, `iniciaEm`, `encerraEm`) (F-26) | Grupo de UX/UI |
| 2 | Tratar produto sem Mercado como “sem ofertas” e abrir o Mercado num produto com ofertas (F-27) | Grupo de UX/UI |
| 3 | Corrigir o rótulo do preço inicial do lote (F-28) | Grupo de UX/UI |
| 4 | Montar o filtro de categoria com as categorias do catálogo (F-22) | Grupo de UX/UI |
| 5 | Mostrar Situação e Ação da tabela de cargas sem rolagem (F-24) e trocar “venceu” por “foi escolhida” (F-25) | Grupo de UX/UI |
| 6 | Nomes legíveis para status, empresas, pedidos e tipos de veículo (F-23) e corrigir os textos da F-29 | Grupo de UX/UI e grupo 5 |
| 7 | Corrigir a acessibilidade e o idioma do mapa (F-08 e F-16) e guardar cópia local da biblioteca (F-07) | Grupo de UX/UI |
| 8 | Indicar o campo vazio na tela de login, em português do Brasil (F-09) | Grupo de UX/UI |
| 9 | Atualizar o README do `projeto-final`, criar testes com respostas reais das APIs (F-30) e remover o `.patch` da raiz (F-21) | Grupo de UX/UI |
| 10 | Confirmar com o grupo de Produtos se o comprador pode editar e excluir produtos do catálogo | Grupo de Teste |
| 11 | Adaptar LOG-04 e LOG-07 ao menu da conta; aposentar LOG-10, N10-03, N10-05, RTR-01 e RTR-08 (recursos removidos) | Grupo de Teste |
| 12 | Refazer os roteiros dos 66 critérios, das regras do professor e de Fornecimentos com serviços simulados, como em `novidades-13-12.cjs`, e rever os critérios que eram da demonstração (UX-GLB-04 e UX-GLB-12) | Grupo de Teste |
| 13 | Criar casos para troca de senha temporária e para Pedidos e Fretes reais | Grupo de Teste |
| 14 | Combinar com os grupos a limpeza dos dados de teste antes da apresentação | Grupo de Teste e demais grupos |

## 18. Riscos

| Risco | Efeito | Tratamento |
|---|---|---|
| Commits direto na `main`, sem PR (8 de 10 nesta rodada) | A F-26 chegou ao site oficial sem revisão; testes removidos sem substituição | Pedir que as mudanças passem por PR, como as do Hugo |
| Testes do projeto sem respostas reais | Diferenças de nome entre a tela e as APIs só aparecem no site (F-26) | Item 9 dos próximos passos |
| Roteiros do QA presos ao modo demo | Sem medida automática de conformidade até a apresentação | Teste manual no site oficial e roteiros novos com serviços simulados (item 12) |
| Dados de teste de outros grupos no catálogo real | Nomes como “QA-Kayky Corrida 37f0” aparecem na apresentação | Item 14 |
| Certificado do ALB com outro nome | O endereço `*.elb.amazonaws.com` não abre no navegador | Usar o site oficial, que aponta para o mesmo ambiente |
| Mapa depende de um serviço de internet externo | Sem conexão, o mapa não aparece | Item 7 |

## 19. Conclusão

O site oficial (https://portal-b2b.printf-pedro.com.br) publica o `d15b935` e funciona com as quatro contas. Desde a última rodada, o grupo de UX/UI ligou Mercado e Negociações às APIs reais e removeu todo o modo demonstração. Com isso, o portal não tem mais dados fictícios, e saíram a faixa de aviso que contradizia as telas reais (F-12 e F-19). A rolagem em 320 px foi corrigida (F-15), e a troca de escopo pelo menu da conta funciona e se mantém ao recarregar. O novo Mercado, porém, chegou ao site com os nomes de campo do mock antigo: o preço aparece como “R$ NaN,NaN” e as datas como “NaN” (F-26, alta). Também há produtos do catálogo que o Mercado não conhece (F-27) e um preço inicial de leilão mostrado por unidade (F-28). Os testes do próprio projeto caíram de 109 para 63 e não pegaram esses defeitos (F-30). O status geral fica amarelo até a F-26 ser corrigida. As outras pendências são de média e baixa prioridade.
