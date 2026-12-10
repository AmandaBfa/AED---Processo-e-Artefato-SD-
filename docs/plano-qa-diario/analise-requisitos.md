# Análise de requisitos duplicados e em conflito — Portal B2B

Feita em 08/12/2026 pelo grupo de QA, sobre as cópias em `repositorios-analisados/` sincronizadas em 07/12/2026.

## Resumo

Foram lidos **605 requisitos** em 11 documentos dos 8 grupos. Cada um foi classificado na planilha [analise-requisitos.csv](analise-requisitos.csv):

| Classificação | Quantidade | O que significa |
| --- | --- | --- |
| Exclusivo | 413 | Só aparece num grupo (regras internas, telas, detalhes do serviço) |
| Duplicado de acordo | 151 | O mesmo assunto aparece em mais de um grupo, sem contradição |
| **Conflito** | **41** | Dois ou mais documentos dizem coisas diferentes sobre o mesmo ponto |

Os 41 requisitos em conflito se resumem a **16 assuntos**, listados abaixo. Dois deles já quebram a integração entre serviços.

## Documentos analisados

| Grupo | Documento | Requisitos |
| --- | --- | --- |
| Infraestrutura (documento geral do portal) | `portal-b2b-kit-infra/docs/03-REQUISITOS-PORTAL-B2B-v1.0.md` | 122 |
| Logística | `portal-b2b-logistica-transporte/docs/especificacoes/ESP-LOG-001_Logistica.md` | 70 |
| UX/UI | `portal-b2b-UI-UX/docs/requisitos/MATRIZ_REQUISITOS.md` | 66 |
| Fornecimento e Produtos | `Sistema-MicServ-SD/docs/documento-de-requisitos.md` | 65 |
| Mercado | `portal-b2b-mercado-negociacao-pedidos/docs/mercado/requisitos.md` | 62 |
| Negociação | `portal-b2b-mercado-negociacao-pedidos/docs/negociacao/requisitos.md` | 52 |
| Pedidos | `portal-b2b-mercado-negociacao-pedidos/docs/pedidos/requisitos.md` | 50 |
| Transportadoras | `portal-b2b-logistica-transporte/docs/especificacoes/ESP-TRP-001_Transportadoras.md` | 50 |
| Autenticação | `Identity-Service/Etapa2/spec_identity_service.md` | 35 |
| Compra e Demanda | `portal-b2b-compra-demanda/docs/especificacoes/ESP-01-demanda-service.md` | 23 |
| Banco de Dados | `BDSD/Requisitos_Originais.md` | 10 |

## Conflitos

### Quebram a integração hoje

| # | Assunto | O que acontece | Requisitos | Quem resolve |
| --- | --- | --- | --- | --- |
| 1 | Cancelamento do pedido | A Logística espera o evento `pedido_cancelado`, mas nenhum serviço publica esse evento. Pedido cancelado nunca chega à Logística. | Logística RF-10 | Pedidos + Logística |
| 2 | Reserva de estoque | Fornecimento publica `quantidade_reservada`, que nenhum serviço consome. Pedidos confirma a reserva por `estoque_atualizado`. O catálogo diz que `pedido_criado` só vai para a Logística, mas Fornecimento também o consome. | Fornecimento RF-14 | Fornecimento + Pedidos + Infra |

### Regras de negócio diferentes

| # | Assunto | Documento geral (Infra) diz | O grupo diz | Requisitos | Quem resolve |
| --- | --- | --- | --- | --- | --- |
| 3 | Cruzamento de demanda e oferta | O sistema faz o match sozinho em até 5 s | O serviço nunca forma pares sozinho; o comprador escolhe a oferta | Infra RF-06; Mercado RF-08, RF-09 | Mercado |
| 4 | Tipo de negociação | 1×1 = venda direta; 1×N = leilão direto; N×1 = leilão reverso (decisão D-10, ainda aberta) | Leilão por sugestão de lote; não existe leilão reverso | Infra RF-07; Mercado RF-06, RF-10 | Mercado |
| 5 | Lances | Lance baixo → 409; no leilão reverso vence o menor | Lance baixo → 422; exige incremento mínimo; lance vencedor é rateado; sem leilão reverso | Infra RF-08; Negociação RF-05, RF-06 | Negociação |
| 6 | Criação do pedido | Exatamente 1 pedido por negociação, criado quando ela fecha | Pedidos temporários criados antes do fechamento, um por negociação e fornecimento | Infra RF-09; Pedidos RF-02, RF-04 | Pedidos |
| 7 | Quem cadastra produto | — | Fornecimento: comprador e fornecedor podem. Autenticação (D-34, D-5): comprador **não** recebe a permissão `produtos:criar` | Fornecimento RF-01 | Fornecimento + Autenticação |

### Arquitetura e plataforma

| # | Assunto | Um lado diz | O outro diz | Requisitos | Quem resolve |
| --- | --- | --- | --- | --- | --- |
| 8 | Catálogo de eventos | Exatamente 15 tópicos (CT-E09) | Os grupos usam ao menos 12 eventos fora do catálogo: `produto_atualizado`, `produto_excluido`, `fornecimento_atualizado`, `demanda_cancelada`, `pedido_temporario_solicitado`, `reserva_estoque_recusada`, `quantidade_reservada`, `entrega_concluida`, `rastreio_atualizado`, `pedido_cancelado` e outros | Infra CT-E08, CT-E09 | Infra + todos |
| 9 | Organização do banco | 1 schema e 1 credencial por serviço, só no próprio schema (RFI-09.3, D-02); Fornecimento, Pedidos e Demanda seguem isso | BDSD v1.1 (09/12): banco compartilhado com credencial e permissões por serviço. Na prática, o script de permissões da Infra libera todas as tabelas de `public` a todos os serviços (reteste do CA-050, `docs/BDSD/reteste-ca050-v1.1/`) | Infra RFI-09.3; Fornecimento RNF-05; Pedidos RNF-05; Negociação RNF-11; BDSD RF-001, RNF-002 | Banco + Infra |
| 10 | Versão do PostgreSQL | PostgreSQL 16 (INF-06) | PostgreSQL 17 (README da Infra, BDSD) | Infra INF-06 | Infra (corrigir documento) |
| 11 | Frontend | 7 frontends em React/Vite, um por domínio (RF-13, RFI-05, SW-08) | Fornecimento e Logística especificam telas próprias; na AWS há um portal único do UX/UI | Infra RF-13, RFI-05, SW-08; Fornecimento RNF-15 a 18; Logística RF-17 | UX/UI + Infra |
| 12 | Verificação de saúde | RF-17: `GET /health` com `{"status":"UP"}`. RNF-05: `/health/live` e `/health/ready` | Os serviços usam `/health` e `/health/ready` | Infra RF-17, RNF-05 | Infra (o próprio documento se contradiz) |
| 13 | Serviço sem estado em memória | Nada de estado em memória (RNF-12) | O Demanda ainda tem armazenamento em memória como alternativa; na AWS, criar e listar demanda dá erro 500 | Infra RNF-12 | Compra e Demanda |

### Autenticação e perfis

| # | Assunto | Documento geral (Infra) diz | Autenticação diz | Requisitos | Quem resolve |
| --- | --- | --- | --- | --- | --- |
| 14 | Duração da sessão | Refresh token de 8 horas | Refresh token de 7 dias (no código do login: `refresh_expires_in = 604800`) | Infra RNF-17; Autenticação RNF-03 | Infra + Autenticação |
| 15 | Cadastro de empresa | `POST /api/v1/usuarios/empresas` | Cadastro de Tenant em `/api/v1/tenants` | Infra RF-01; Autenticação RF-07 | Infra + Autenticação |
| 16 | Nomes dos perfis | comprador, fornecedor, transportadora, admin | Escopos BUYER, SUPPLIER, CARRIER, TENANT_ADMIN. Na AWS, sem escopo escolhido, Demanda responde 401 e os outros serviços 403 | Infra RF-02.2; Autenticação RF-02 | Autenticação + serviços |

## Duplicados de acordo

Requisitos repetidos sem contradição. Basta testar uma vez por serviço, usando o critério do grupo dono.

**Requisitos de negócio revisados um a um:**

| Assunto | Onde aparece |
| --- | --- |
| Criar demanda pontual | Infra RF-05.1; Compra e Demanda RF-01 |
| Demanda recorrente (frequência em segundos) | Infra RF-05.2; Compra e Demanda RF-04 |
| Estados do pedido | Infra RF-10; Pedidos RF-06, RF-07 |
| Abrir solicitação de frete | Infra RF-11.1; Logística RF-01 |
| Cotações das transportadoras | Infra RF-11.2; Transportadoras RF-01; Logística RF-02 |
| Escolha do frete (menor preço, depois prazo) | Infra RF-12; Logística RF-06 a RF-08. A Logística acrescenta desempates (pontualidade, ordem alfabética) |
| Catálogo de produtos | Infra RF-03; Fornecimento RF-02, RF-06 |
| Ofertas e estoque | Infra RF-04; Fornecimento RF-09, RF-13, RF-15 |
| Senha em hash e suspensão de usuário | Infra RF-02.1; Autenticação RF-10, RNF-01 |

**Temas técnicos repetidos em vários grupos** (classificados por palavra-chave):

| Tema | Requisitos |
| --- | --- |
| Idempotência, retry e DLT do consumidor | 22 |
| Latência e carga | 16 |
| Saúde, prontidão e métricas | 13 |
| Autenticação JWT (401) | 11 |
| correlationId | 10 |
| Containers e imagens | 9 |
| Formato de erro RFC 7807 | 8 |
| Envelope e chave de partição dos eventos | 8 |
| Publicação durável (outbox) | 8 |
| Autorização por perfil (403) | 6 |
| Pool de conexões, isolamento, logs, contratos | 13 |

## O que o QA faz com isso

1. Os conflitos 1 e 2 entram como **falha de integração** nos relatórios de Pedidos, Logística e Fornecimento.
2. Os conflitos 3 a 16 entram como **pendência** nos relatórios dos grupos indicados na coluna "Quem resolve". O QA não decide qual lado está certo.
3. Nos duplicados de acordo, a matriz de rastreabilidade de cada dupla aponta para o requisito do grupo dono e cita o do documento geral como referência.

## Como foi feito e limites

- O inventário é gerado por `qa-diario/inventario_requisitos.py`, e a classificação por `qa-diario/analise_requisitos.py`. Os dois podem ser rodados de novo quando os grupos mudarem os documentos.
- Os conflitos e os duplicados de negócio foram **revisados à mão**, comparando os documentos e o código dos serviços. Os eventos fora do catálogo foram conferidos no código-fonte.
- Os duplicados técnicos são agrupados **por palavra-chave**. Alguns casos ficam imprecisos (por exemplo, um requisito sobre arquivos em disco caiu no tema "containers"), mas nenhum esconde um conflito.
- Regras de negócio internas (RN) e requisitos de tela (UX) foram tratados como exclusivos. Não houve comparação de RN entre grupos diferentes, exceto quando envolvem eventos.
- O grupo de Autenticação tem uma especificação mais nova em `Etapa2/spec-v2/`. Foi usada a especificação consolidada (`spec_identity_service.md`).
