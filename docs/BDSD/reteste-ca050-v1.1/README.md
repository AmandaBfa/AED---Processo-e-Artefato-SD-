# Reteste do CA-050 (DR-BD-002 v1.1)

**Resultado: não atendido.** Cada serviço tem credencial própria e os schemas de domínio estão isolados, mas os 9 serviços podem ler, inserir, alterar e apagar todas as tabelas compartilhadas do schema `public`.

Executado em 09/12/2026 pelo Claude (agente de IA), a pedido do grupo de QA. Acompanhamento: [BDSD#1](https://github.com/zzMaverick/BDSD/issues/1) e [BDSD#23](https://github.com/zzMaverick/BDSD/issues/23).

## Ambiente

| Item | Valor |
| --- | --- |
| Banco | PostgreSQL 17.12 descartável, em Docker (o RDS usa 17.6) |
| BDSD | `ee0e2e0` (com o PR #32, DR-BD-002 v1.1) |
| Infra | `3b69e72` |
| Ordem | igual à da AWS: `00_criar_roles.sql` (Infra) → `01_estrutura.sql`, `02_carga_perfis.sql` e as 16 migrations (BDSD) → `01_roles_e_permissoes.sql` (Infra) |

O QA não tem acesso ao RDS. O roteiro da seção 5 do `REVISAO_REQUISITOS.md` prevê o teste em ambiente com as migrations e o script de permissões aplicados. Os 20 scripts rodaram sem erro ([log-aplicacao.log](log-aplicacao.log)).

## Resultado por item do roteiro

| Item do roteiro (seção 5) | Resultado |
| --- | --- |
| 1. Credenciais por serviço e matriz aprovada | Credenciais: **OK** (senha errada é recusada). Matriz aprovada: **não publicada**. A referência usada foi o dono de cada tabela |
| 2. Operações autorizadas e tentativas indevidas | Schemas de domínio: **OK**. Tabelas de `public`: **falha** (8 de 8 tentativas indevidas foram aceitas) |
| 3. RLS em Demanda com dois compradores | **Não testável:** as tabelas de Demanda não têm RLS. O RLS está só em `seguranca_lab/`, fora das migrations |
| 4. Reaplicar o script e conferir a matriz | **OK:** a matriz não muda |

## Tentativas com o login de cada serviço

Cada operação rodou em `BEGIN … ROLLBACK`, sem gravar nada ([tentativas-com-login.csv](tentativas-com-login.csv)).

| Serviço | Operação | Esperado | Obtido |
| --- | --- | --- | --- |
| svc_usuarios | login com senha errada | bloqueado | bloqueado |
| svc_logistica | ler `pedidos.pedido_temporario` | bloqueado | bloqueado |
| svc_mercado | ler `usuarios.user_account` | bloqueado | bloqueado |
| svc_produtos | apagar em `fornecimentos.oferta` | bloqueado | bloqueado |
| svc_demanda | ler `logistica.entrega` | bloqueado | bloqueado |
| svc_usuarios | ler `public.pedido` | bloqueado | **permitido** |
| svc_usuarios | alterar `public.pedido` | bloqueado | **permitido** |
| svc_logistica | apagar em `public.produto` | bloqueado | **permitido** |
| svc_transportadoras | alterar `public.empresa` | bloqueado | **permitido** |
| svc_demanda | apagar em `public.pedido` | bloqueado | **permitido** |
| svc_mercado | alterar `public.cotacao_frete` | bloqueado | **permitido** |
| svc_produtos | apagar em `public.empresa` | bloqueado | **permitido** |
| svc_negociacao | alterar `public.demanda` | bloqueado | **permitido** |
| svc_mercado | inserir em `fornecimentos.fornecimento_oferta` | a confirmar | permitido (migration 008) |

## Matriz efetiva

São 729 combinações (9 serviços × 81 tabelas): [matriz-efetiva.csv](matriz-efetiva.csv).

- Em `public`, os 9 serviços têm SELECT, INSERT, UPDATE e DELETE nas 16 tabelas: 128 combinações de escrita em tabela de outro domínio.
- A causa é o `01_roles_e_permissoes.sql` da Infra, que concede `ALL TABLES IN SCHEMA public` a todos.
- Nos schemas de domínio, só há leituras cruzadas concedidas de propósito pelas migrations. A única escrita cruzada é a do Mercado em `fornecimentos.fornecimento_oferta`.

## Para confirmar no RDS

A Infra pode rodar [consulta-permissoes.sql](consulta-permissoes.sql) no RDS. A consulta só lê o catálogo e não altera nada. Se o resultado for igual a `matriz-efetiva.csv`, o banco real está como o testado.

## Como reproduzir

```sh
# PostgreSQL 17 com usuário portal_admin e banco portal_b2b; BDSD e Infra copiados para /bdsd e /kit no container
bash scripts/ca050_aplicar.sh log.txt <pasta-do-BDSD>
docker exec qa-ca050 psql -U portal_admin -d portal_b2b -f consulta-permissoes.sql > matriz.csv
bash scripts/ca050_tentativas.sh > tentativas.csv
python3 scripts/ca050_avaliar.py matriz.csv
```
