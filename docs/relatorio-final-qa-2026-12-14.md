# Relatório final de QA, 07 a 14/12/2026

Dupla de QA: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno.
Grupos: Compra e Demanda (`LuccaStuart/portal-b2b-compra-demanda`) e Mercado, Negociação/Leilão e Pedidos (`brunnoalexcson/portal-b2b-mercado-negociacao-pedidos`).
Escopo: só o servidor online da AWS de integração, hoje em `https://portal-b2b.printf-pedro.com.br`. Nenhum teste local. Dias 11, 12 e 13/12 sem teste da dupla.

## Situação de 14/12

Os dois grupos estão APROVADOS. Coleta READY com 4 de 4 logins, 79 verificações de robustez, 20 de segurança, 7 de visão por persona e concorrência (2 aceites e 8 lances simultâneos, sem duplicar), um leilão completo e uma carga leve de 600 leituras sem erro 5xx. O portal deixou de ser demonstração e usa a API real em todas as telas.

## O que foi corrigido pelos grupos desde 07/12

- O vínculo `fornecimento_oferta` passou a ser gravado e o primeiro fluxo de venda direta fechou na AWS (issues #56 e BDSD#25).
- Mercado: mensagem de espera no 404 e no 422 (#62). A oferta que não chegava ao Mercado era unidade `pacote` fora do contrato (#61).
- Compra e Demanda: rotas de demandas abertas para fornecedor e `TENANT_ADMIN` (PRs #43 e #44).
- Mercado: aceite de sugestão com `duracaoLeilaoMinutos` (DG-73). Funcionou na AWS: leilão de 3 minutos encerrou em 186 s.
- Pedidos: o fluxo até `FRETE_SELECIONADO` roda pelo portal.
- Portal: telas de Demandas, Negociações, Pedidos, Mercado, Fretes e Produtos ligadas à API.
- Domínio novo com certificado válido, HSTS e `Permissions-Policy`.

## Issues da dupla

Fechadas hoje: Mercado #61, #62 e #63. Fechada pelo grupo: #46. Abertas hoje: Mercado #65 (404 de `recusar` logo depois de abrir a negociação, sem aviso de espera) e Compra e Demanda #45 (`produtoId` fora do formato UUID responde 200 e o resumo devolve o valor enviado). Seguem abertas: Mercado #57 (NEG-CA-60, exige acesso ao banco) e Compra e Demanda #35 (Banco).

## O que ficou sem testar de fora

- NEG-CA-60 (#57): precisa conectar no banco com `svc_negociacao`.
- NEG-CA-58 (p95 do roteiro completo): o grupo mediu só local, e o resultado dele foi "não atendido". A carga leve de hoje deu p95 abaixo de 560 ms nas listas, mas não é o critério.
- Lance de um segundo comprador de outra empresa, abertura de venda direta e destino do pedido pelo portal, e a Filial (a conta da dupla só tem a Matriz). Fornecedor, administrador do grupo e transportador foram lidos no portal.
- Carga alta no ambiente compartilhado, de propósito.
- Falta `Content-Security-Policy` no portal.

## Observação aberta

Leilão deserto e venda direta recusada geram pedido `CANCELADO` sem comprador (`compradorId` nulo, "Sem comprador (temporário)" no portal), inclusive de R$ 12.000,00. Pergunta ao grupo de Pedidos se é regra. Detalhe no status report do grupo.

## Dados de teste a limpar (SQL do grupo, #63)

Dos dias 10 e 14/12: pedidos cancelados `02a49066…`, `0617ce87…`, `43d9cfda…` e `b4670168…`, e os pedidos `73cd0013…`, `b9831b75…` e `57dd1eb0…`, negociações `332dfb10…`, `43735083…`, `8ce67585…`, `69cdd5af…` e `9cc25d29…`, oferta `d98be4a6…`. Demandas QA-AUTO foram canceladas. Registro completo em `qa-diario/log-dados-criados.jsonl`.

Relatórios do dia: `portal-b2b-compra-demanda/status-reports/2026-12-14.md` e `portal-b2b-mercado-negociacao-pedidos/status-reports/2026-12-14.md`.
