# Relatório diário de QA — UX/UI
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-07 23:49 · Repositório: HugoParzival007/portal-b2b-UI-UX<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **7 verificações** automáticas no ambiente da AWS de integração: 5 passaram, 0 falharam, 2 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 00:21 | `8352bb4` | HugoParzival007 | feat(projeto-final): rastreamento real com a API de Logística do grupo 5 |
| 08:25 | `2135635` | HugoParzival007 | ci(deploy): frontend na AWS roda o server.js em Node no lugar do Nginx |
| 08:38 | `3c5faf7` | HugoParzival007 | feat(projeto-final): repasse autenticado /api/demandas/* para o demanda-service |
| 12:15 | `76ac52e` | HugoParzival007 | Merge pull request #17 from HugoParzival007/rastreamento-logistica-real |
| 12:16 | `93f9542` | HugoParzival007 | Merge pull request #19 from HugoParzival007/proxy-demandas |
| 12:18 | `2daeb3c` | HugoParzival007 | Merge remote-tracking branch 'origin/main' into deploy-aws-node |
| 12:19 | `b0e76c0` | HugoParzival007 | Merge pull request #18 from HugoParzival007/deploy-aws-node |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Tela de entrada abre no computador e no celular | 2 de 2 telas capturadas. Título: Entrar · Portal B2B. |
| Atenção | Tela de entrada carrega todos os arquivos | O navegador registrou recurso não encontrado (404) ao abrir a página. |
| Passou | Conta **administrador** entra no portal pela tela de login | Chegou em `/dashboard` — Visão geral · Portal B2B (demo) (escolheu Matriz B2B Integracao — Comprador). |
| Passou | Conta **vendedor** entra no portal pela tela de login | Chegou em `/fornecimentos` — Fornecimentos · Portal B2B (demo). |
| Passou | Conta **comprador** entra no portal pela tela de login | Chegou em `/dashboard` — Visão geral · Portal B2B (demo) (escolheu Filial B2B Integracao — Comprador). |
| Passou | Conta **transportador** entra no portal pela tela de login | Chegou em `/fretes/solicitacoes` — Solicitações de frete · Portal B2B (demo). |
| Atenção | Portal mostra dados reais dos microsserviços | O login é real (Identity-Service), mas a tela avisa: "Dados de negócio fictícios, guardados só na memória desta aba". Produtos, fornecimentos, demandas e fretes mostrados no portal ainda não vêm das APIs. |

## Pontos de atenção

- **Tela de entrada carrega todos os arquivos:** O navegador registrou recurso não encontrado (404) ao abrir a página.
- **Portal mostra dados reais dos microsserviços:** O login é real (Identity-Service), mas a tela avisa: "Dados de negócio fictícios, guardados só na memória desta aba". Produtos, fornecimentos, demandas e fretes mostrados no portal ainda não vêm das APIs.

## Evidências (telas)

<div class='grade'><figure><img src='../evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='../evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='../evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='../evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='../evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='../evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='../evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='../evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).