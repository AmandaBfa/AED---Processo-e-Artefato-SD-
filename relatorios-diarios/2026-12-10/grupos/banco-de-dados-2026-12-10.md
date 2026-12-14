# Relatório diário de QA — Banco de Dados
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: zzMaverick/BDSD<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Verificações automáticas: **26**. 25 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 1 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 14 | 25 | 0 | 0 | 1 | <span class='st-v'>APROVADO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### No registro de falhas do QA
| ID | Falha | Prioridade | Situação |
|---|---|---|---|
| BD F‑001 | CA-050: os 9 serviços podiam ler, criar, alterar e apagar todas as tabelas compartilhadas do banco | Alta | Resolvido — Corrigido em 10/12 (migration 021, RLS por serviço); 20 de 20 tentativas corretas no banco recriado |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #35 | Trilha de auditoria (022): o login de migração pode desligar a gravação | 10/12 | FECHADA hoje |
| #34 | Implantação da 021 no RDS antes dos patches da Infra e de Produtos | 10/12 | Aberta |
| #25 | Quem grava cada tabela do public | 07/12 | Aberta |
| #23 | [QA] Revisão do banco: migration 006 quebra o contrato, testes não cobrem o estado atual e verificações no RDS | 07/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 07:56 | `a419e95` | joaopedrolima | feat(banco): aplica RLS por serviço no public e integra migrations 017–021 (#25) |
| 11:13 | `fe58854` | Auditoria BDSD | feat(banco): trilha de auditoria por trigger (migration 022) |
| 11:35 | `1c3147c` | Luis Fernando | Merge remote-tracking branch 'origin/main' into dev |
| 11:43 | `08bea7c` | Luis | Merge pull request #33 from zzMaverick/dev |
| 12:55 | `54e5a4e` | Luis | docs: documenta a trilha de auditoria no README |
| 13:16 | `3f0a08f` | Luis | docs: atualiza hash do README |
| 13:19 | `500d5c2` | Luis | Merge pull request #36 from zzMaverick/dev |
| 15:13 | `55bb4ba` | Rael | Protege os gatilhos da trilha de auditoria contra DDL de domínio |
| 15:14 | `2b64d50` | Rafael Miranda | Merge pull request #37 from zzMaverick/codex/35-integridade-auditoria |
| 15:21 | `c840c21` | Rael | Preserva a leitura de empresa por coluna após os GRANTs da integração |
| 15:22 | `8648809` | Rafael Miranda | Merge pull request #38 from zzMaverick/codex/34-permissoes-empresa |
| 16:13 | `5124cb2` | Lulro | feat(usuarios): catálogo de funções de acesso por tipo de usuário (025) |
| 19:27 | `09d00fc` | João Pedro | Merge pull request #39 from Lulro/fun-acessar-sistema |
| 19:34 | `23bbfac` | joaopedrolima | fix(ci): espera 23503 na violação de FK em PostgreSQL 17 |

## Mudanças em relação ao último teste válido
| Verificação | Antes | Agora |
|---|---|---|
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
| Passou | Banco PostgreSQL (RDS) acessível | portal-b2b-integracao-rds.c5gmwksy22s1.us-east-2.rds.amazonaws.com:5432 reachable |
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

- **Scripts de aceitação do BDSD em banco descartável:** Ainda não automatizado na rodada diária; validação manual da dupla.

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).