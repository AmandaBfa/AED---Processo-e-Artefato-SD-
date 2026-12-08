# Teste manual na AWS — UX/UI — 08/12/2026

- **Quem testou:** Lavínia Maria Moreira Silva
- **Ambiente:** https://portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com
- **Commit do frontend:** `b0e76c0` (último da main no dia; não foi confirmado se é o publicado na AWS)
- **Navegador:** Microsoft Edge
- **Horário:** das 18h às 20h, aproximadamente
- **Contas:** comprador e administrador (senhas não registradas)

## Passos

| Passo | O que foi feito | Esperado | Obtido | Resultado | Evidência |
|---|---|---|---|---|---|
| 1 | Abrir o portal sem sessão | Tela "Entrar" | Apareceu. O erro 404 do console não foi conferido | OK | — |
| 2 | Entrar com os campos vazios | Indicar o campo que falta | "Formato de e-mail ou política de palavra-passe violada" | FALHOU (F-09) | [print](evidencias/aws-F-09-login-vazio.png) |
| 3 | E-mail inventado e senha errada | Erro claro, sem entrar | "Credenciais inválidas" | OK | [print](evidencias/aws-login-credenciais-invalidas.png) |
| 4 | Entrar como comprador | Escolha de empresa sem repetições | Duas opções diferentes (Filial e Matriz) | OK | [print](evidencias/aws-contexto-comprador.png) |
| 5 | F5 dentro do portal | Continuar logada | Continuou | OK | — |
| 6 | Sair e usar o "voltar" | Não mostrar o portal | Ficou no login | OK | — |
| 7 | Menu, itens fora do recorte, tela de outro perfil e endereço `/abc` | Tela ou aviso correspondente | Como esperado | OK | [print](evidencias/aws-pagina-nao-encontrada.png) |
| 8 | Demanda vazia, quantidade "abc" e publicação válida | Mensagens por campo e confirmação | Como esperado | OK | [print](evidencias/aws-demanda-campos-obrigatorios.png), [print](evidencias/aws-demanda-publicada.png) |
| 9 | Sair da demanda no meio | Perguntar antes de descartar | Perguntou | OK | — |
| 10 | Enviar destino do pedido vazio | Pedir cidade e UF | Pediu | OK | [print](evidencias/aws-destino-pedido.png) |
| 11 | NG-2048: contraproposta vazia e seleção de fornecedor; lance vazio em um leilão | Pedir os campos; registrar a seleção | Funcionou. Há um defeito visual no selo (F-13) | OK, com falha visual | [print](evidencias/aws-contraproposta-vazia.png), [print](evidencias/aws-F-13-selo-cortado.png) |
| 12 | Entrega simulada FR-1084 e ocorrência vazia | Mapa, linha do tempo e campos obrigatórios | Como esperado | OK | [print](evidencias/aws-ocorrencia-vazia.png) |
| 13–15 | Fornecimentos com a conta de vendedor | — | Conta de vendedor com problema na senha; aguarda a equipe de Fornecimento. Verificado com o administrador nos passos 27 e 28 | BLOQUEADO | — |
| 16 | Falha de leitura simulada | Erro com "Tentar novamente" | Como esperado | OK | [print](evidencias/aws-falha-leitura.png) |
| 17 | Listas vazias simuladas | Aviso de lista vazia | Como esperado | OK | [print](evidencias/aws-listas-vazias.png) |
| 18 | Falha de envio da demanda | Erro sem apagar os dados | Dados mantidos; mensagem com erro de concordância (F-14) | OK, com falha de texto | [print](evidencias/aws-F-14-falha-de-envio.png) |
| 19 | Mapa indisponível | Aviso e informações em texto | Como esperado | OK | [print](evidencias/aws-mapa-indisponivel.png) |
| 20 | Largura 320: Visão geral, Demandas, Pedidos, FR-1084 e Fornecimentos | Sem rolagem lateral | Rolagem lateral em Fornecimentos (tela de troca de perfil) | FALHOU (F-15) | [print](evidencias/aws-F-15-320-rolagem-lateral.png) |
| 21 | Menu no celular | Abrir por cima e levar à tela escolhida | Como esperado | OK | [print](evidencias/aws-320-menu.png) |
| 22 | Largura 768: Visão geral e NG-2048 | Nada cortado ou sobreposto | Nada cortado (ver O-5) | OK | [print](evidencias/aws-768-visao-geral.png) |
| 23 | Login e navegação só com teclado | Entrar e ver o foco | Como esperado | OK | — |
| 24 | Fechar a ocorrência com Esc | Fechar e devolver o foco ao botão | Como esperado | OK | — |
| 25 | Tab no mapa de FR-1084 | Sem foco em elemento que o leitor de tela não anuncia | O foco entra no mapa; zoom em inglês (F-16) | FALHOU (F-08) | [print](evidencias/aws-F-08-F-16-zoom-do-mapa.png) |
| 26 | Entrar como administrador | Opções sem repetição | Comprador, Fornecedor e Administrador da empresa, sem repetição | OK | [print](evidencias/aws-contexto-administrador.png) |
| 27 | Novo fornecimento: vazio, válido e com preço 0 | Mensagens, entrada na lista e "Fora da vitrine" | Como esperado | OK | [print](evidencias/aws-admin-fornecimento-vazio.png), [print](evidencias/aws-admin-publicado.png), [print](evidencias/aws-admin-fora-da-vitrine.png) |
| 28 | Alterar sem mudar nada e encerrar a oferta | Pedir preço ou quantidade; "Zerada" | Como esperado | OK | [print](evidencias/aws-admin-alterar-vazio.png), [print](evidencias/aws-admin-zerada.png) |
| — | Telas da Transportadora | — | Nenhuma das contas usadas tem esse papel | BLOQUEADO | — |

## Falhas novas

Detalhes em [`registro-de-falhas.md`](registro-de-falhas.md).

| ID | Prioridade | Falha |
|---|---|---|
| F-13 | Média | Selo "Destaque ilustrativo" cortado na NG-2048 |
| F-14 | Baixa | "A publicação da demanda não foi concluído" |
| F-15 | Média | Rolagem lateral em 320 px na tela de troca de perfil |
| F-16 | Baixa | Botões de zoom do mapa em inglês |

## Observações (gravidade baixa)

| ID | Observação |
|---|---|
| O-1 | Em Fretes, com erro, o link "Ver a entrega simulada #FR-1084" aparece duas vezes ([print](evidencias/aws-fretes-erro-logistica.png)) |
| O-2 | A confirmação da demanda mostra os dados em formato de código, como `quantidade_milesimos: 10000` ([print](evidencias/aws-demanda-publicada.png)) |
| O-3 | As datas seguem relógios fictícios: a demanda aceita a partir de 14/04/2025 (a tela avisa) e o destino do pedido chama 20/11/2026 de "hoje" (sem avisar) |
| O-4 | O filtro "Situação" das negociações usa nomes diferentes da tabela; por exemplo, "Venda fechada" fica em "Encerrado" ([print](evidencias/aws-filtro-situacao.png)) |
| O-5 | Em 768 px o cabeçalho quebra em três linhas, com a busca acima do logo ([print](evidencias/aws-768-visao-geral.png)) |

## Falha de integração (para o grupo de Logística)

Com o comprador, `GET /api/logistica/entregas?page=1&size=20` respondeu **500**. A tela do portal mostrou o erro com clareza e ofereceu tentar de novo.

![Console com o erro 500](evidencias/aws-console-logistica-500.png)
