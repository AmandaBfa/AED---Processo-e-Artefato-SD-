# Relatório diário de QA — Banco de Dados
<p class='meta'>Dia: 15/12/2026 (terça-feira) · Gerado em: 2026-12-16 17:24 · Repositório: zzMaverick/BDSD<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **28**. 25 passaram, 0 falharam, 2 com atenção, 0 inconclusivas e 1 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 14 | 25 | 0 | 0 | 1 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 24 | 0 | 0 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 12/12 | 0 | 24 | 0 | 0 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 13/12 | 0 | 24 | 0 | 0 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 14/12 | 4 | 25 | 0 | 2 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 15/12 | 0 | 25 | 0 | 2 | 1 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Sem tabelas provisórias que copiam dados de outro schema (migrations 011 e 014) | Atenção | 14/12 | Aberto |
| Sem índices iguais na mesma tabela | Atenção | 14/12 | Aberto |

### No registro de falhas do QA
| ID | Falha | Prioridade | Situação |
|---|---|---|---|
| BD F‑001 | CA-050: os 9 serviços podiam ler, criar, alterar e apagar todas as tabelas compartilhadas do banco | Alta | Resolvido — Corrigido em 10/12 (migration 021, RLS por serviço); 20 de 20 tentativas corretas no banco recriado |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #40 | Identity: Pedido 1 da gestão de usuários (migração AddUserManagement), ambiente integracao | 14/12 | Aberta |
| #34 | Implantação da 021 no RDS antes dos patches da Infra e de Produtos | 10/12 | Aberta |
| #25 | Quem grava cada tabela do public | 07/12 | Aberta |
| #23 | [QA] Revisão do banco: migration 006 quebra o contrato, testes não cobrem o estado atual e verificações no RDS | 07/12 | Aberta |

## O que mudou no código no dia
Nenhum commit na `main` neste dia.

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Banco PostgreSQL (RDS) acessível | database: UP |
| Não testado | Scripts de aceitação do BDSD em banco descartável | Ainda não automatizado na rodada diária; validação manual da dupla. |
| Passou | Migrations numeradas sem lacuna nem número repetido (26 arquivos) | lacunas: -; repetidos: - |
| Passou | RLS das tabelas compartilhadas está nas migrations (chega à AWS) | migrations com RLS: 001_schema_usuarios.sql, 021_rls_public_por_servico.sql |
| Passou | Banco recriado do zero na ordem do deploy da AWS (31 scripts) | BDSD 6a12674 + Infra 0faafb9; com erro: nenhum |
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
| Atenção | Sem tabelas provisórias que copiam dados de outro schema (migrations 011 e 014) | mercado.produto repete public.produto; mercado.oferta repete public.fornecimento; mercado.demanda repete public.demanda; negociacao.negociacao repete demanda, oferta e pedido; negociacao.oferta_leilao repete oferta, pedido e lote |
| Atenção | Sem índices iguais na mesma tabela | usuarios.tenant_member: usuarios.ak_tenant_member_id_tenant_id = usuarios.uq_tenant_member_id_tenant_id |

## Pontos de atenção

- **Scripts de aceitação do BDSD em banco descartável:** Ainda não automatizado na rodada diária; validação manual da dupla.
- **Sem tabelas provisórias que copiam dados de outro schema (migrations 011 e 014):** mercado.produto repete public.produto; mercado.oferta repete public.fornecimento; mercado.demanda repete public.demanda; negociacao.negociacao repete demanda, oferta e pedido; negociacao.oferta_leilao repete oferta, pedido e lote
- **Sem índices iguais na mesma tabela:** usuarios.tenant_member: usuarios.ak_tenant_member_id_tenant_id = usuarios.uq_tenant_member_id_tenant_id

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).