# Relatório diário de QA — Banco de Dados
<p class='meta'>Dia: 11/12/2026 (sexta-feira) · Gerado em: 2026-12-11 23:01 · Repositório: zzMaverick/BDSD<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 24 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 1 ainda sem teste automático.

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Ambiente da AWS no ar | novo | Inconclusivo |
| Migrations numeradas sem lacuna nem número repetido (24 arquivos) | novo | Passou |
| RLS das tabelas compartilhadas está nas migrations (chega à AWS) | novo | Passou |
| Banco recriado do zero na ordem do deploy da AWS (29 scripts) | novo | Passou |
| CA-050 svc_usuarios: SELECT 1 → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_pedidos: SELECT current_user → esperado PERMITIDO | novo | Passou |
| CA-050 svc_produtos: UPDATE public.produto SET nome = nome → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_demanda: UPDATE public.demanda SET status = status → esperado PERMITIDO | novo | Passou |
| CA-050 svc_produtos: SELECT count(*) FROM public.produto → esperado PERMITIDO | novo | Passou |
| CA-050 svc_pedidos: UPDATE public.pedido SET status = status → esperado PERMITIDO | novo | Passou |
| CA-050 svc_demanda: SELECT count(*) FROM public.demanda → esperado PERMITIDO | novo | Passou |
| CA-050 svc_transportadoras: SELECT count(*) FROM public.pedido → esperado PERMITIDO | novo | Passou |
| CA-050 svc_logistica: SELECT count(*) FROM pedidos.pedido_temporario → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_mercado: SELECT count(*) FROM usuarios.user_account → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_demanda: SELECT count(*) FROM logistica.entrega → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_usuarios: SELECT count(*) FROM public.pedido → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_usuarios: UPDATE public.pedido SET status = status → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_logistica: DELETE FROM public.produto → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_transportadoras: UPDATE public.empresa SET email = email → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_demanda: DELETE FROM public.pedido → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_mercado: UPDATE public.cotacao_frete SET status = status → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_produtos: DELETE FROM public.empresa → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_negociacao: UPDATE public.demanda SET status = status → esperado BLOQUEADO | novo | Passou |
| CA-050 svc_pedidos: DELETE FROM public.demanda → esperado BLOQUEADO | novo | Passou |
| Permissões efetivas no public não vão além da matriz aprovada (#25, migration 021) | novo | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Não testado | Scripts de aceitação do BDSD em banco descartável | Ainda não automatizado na rodada diária; validação manual da dupla. |
| Passou | Migrations numeradas sem lacuna nem número repetido (24 arquivos) | lacunas: -; repetidos: - |
| Passou | RLS das tabelas compartilhadas está nas migrations (chega à AWS) | migrations com RLS: 001_schema_usuarios.sql, 021_rls_public_por_servico.sql |
| Passou | Banco recriado do zero na ordem do deploy da AWS (29 scripts) | com erro: nenhum |
| Passou | CA-050 svc_usuarios: SELECT 1 → esperado BLOQUEADO | obtido BLOQUEADO: psql: error: connection to server at "172.17.0.2", port 5432 failed: FATAL:  password authentication failed fo |
| Passou | CA-050 svc_pedidos: SELECT current_user → esperado PERMITIDO | obtido PERMITIDO: svc_pedidos  |
| Passou | CA-050 svc_produtos: UPDATE public.produto SET nome = nome → esperado BLOQUEADO | obtido BLOQUEADO: UPDATE 0  |
| Passou | CA-050 svc_demanda: UPDATE public.demanda SET status = status → esperado PERMITIDO | obtido PERMITIDO: UPDATE 1  |
| Passou | CA-050 svc_produtos: SELECT count(*) FROM public.produto → esperado PERMITIDO | obtido PERMITIDO: 1  |
| Passou | CA-050 svc_pedidos: UPDATE public.pedido SET status = status → esperado PERMITIDO | obtido PERMITIDO: UPDATE 1  |
| Passou | CA-050 svc_demanda: SELECT count(*) FROM public.demanda → esperado PERMITIDO | obtido PERMITIDO: 1  |
| Passou | CA-050 svc_transportadoras: SELECT count(*) FROM public.pedido → esperado PERMITIDO | obtido PERMITIDO: 1  |
| Passou | CA-050 svc_logistica: SELECT count(*) FROM pedidos.pedido_temporario → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for schema pedidos LINE 1: SELECT count(*) FROM pedidos.pedido_temporario            |
| Passou | CA-050 svc_mercado: SELECT count(*) FROM usuarios.user_account → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for schema usuarios LINE 1: SELECT count(*) FROM usuarios.user_account               |
| Passou | CA-050 svc_demanda: SELECT count(*) FROM logistica.entrega → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for schema logistica LINE 1: SELECT count(*) FROM logistica.entrega                  |
| Passou | CA-050 svc_usuarios: SELECT count(*) FROM public.pedido → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table pedido  |
| Passou | CA-050 svc_usuarios: UPDATE public.pedido SET status = status → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table pedido  |
| Passou | CA-050 svc_logistica: DELETE FROM public.produto → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table produto  |
| Passou | CA-050 svc_transportadoras: UPDATE public.empresa SET email = email → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table empresa  |
| Passou | CA-050 svc_demanda: DELETE FROM public.pedido → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table pedido  |
| Passou | CA-050 svc_mercado: UPDATE public.cotacao_frete SET status = status → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table cotacao_frete  |
| Passou | CA-050 svc_produtos: DELETE FROM public.empresa → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table empresa  |
| Passou | CA-050 svc_negociacao: UPDATE public.demanda SET status = status → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table demanda  |
| Passou | CA-050 svc_pedidos: DELETE FROM public.demanda → esperado BLOQUEADO | obtido BLOQUEADO: ERROR:  permission denied for table demanda  |
| Passou | Permissões efetivas no public não vão além da matriz aprovada (#25, migration 021) | além da matriz: nada |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).
- **Scripts de aceitação do BDSD em banco descartável:** Ainda não automatizado na rodada diária; validação manual da dupla.

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).