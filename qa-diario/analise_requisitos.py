"""Classifica cada requisito do inventário: exclusivo, duplicado de acordo, ou em conflito.

Entrada: docs/plano-qa-diario/inventario-requisitos.csv (gerado por inventario_requisitos.py)
Saída:   docs/plano-qa-diario/analise-requisitos.csv

A classificação junta duas coisas:
  1. TEMAS: requisitos que tratam do mesmo assunto (por palavras-chave) são duplicados entre si.
  2. CONFLITOS: lista revisada à mão (CONFLITOS abaixo), que tem prioridade sobre o tema.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ENTRADA = REPO / "docs" / "plano-qa-diario" / "inventario-requisitos.csv"
SAIDA = REPO / "docs" / "plano-qa-diario" / "analise-requisitos.csv"

# Temas transversais: (nome, regex sobre id+requisito+critério)
TEMAS = [
    ("Formato de erro RFC 7807", r"rfc ?7807|problem\+json|formato único de erro|modelo de erro"),
    ("correlationId / rastreio", r"correla[çc][ãa]o|correlationid|x-correlation-id|rastrear o fluxo"),
    ("Saúde, prontidão e métricas", r"/health|health check|prontid[ãa]o|/metrics|sa[úu]de e m[ée]tricas|endpoint de sa[úu]de"),
    ("Idempotência, retry e DLT do consumidor", r"idempot|dead letter|\bdlt\b|retentativ|retry|processed_events"),
    ("Envelope e chave de partição dos eventos", r"envelope|chave de parti|aggregateid|chave da mensagem|ordena[çc][ãa]o"),
    ("Publicação durável (outbox, acks)", r"outbox|acks=all|publica[çc][ãa]o dur[áa]vel|durabilidade de eventos"),
    ("Pool de conexões ao banco", r"pool|conex[õo]es (com|ao) (o )?banco|no m[áa]ximo 5 conex"),
    ("Latência e carga", r"p95|lat[êe]ncia|tempo de resposta|desempenho"),
    ("Logs estruturados em JSON", r"logs? (estruturados|em json|centralizados)|stdout"),
    ("Autenticação JWT (401)", r"\b401\b|jwt|token (expirado|inv[áa]lido)|autenticar e autorizar|autentica[çc][ãa]o por"),
    ("Autorização por perfil (403)", r"\b403\b|rbac|controle de acesso|perfil necess|escopo"),
    ("Isolamento de dados no banco", r"pr[óo]prio schema|schema pr[óo]prio|isolamento de dados|credencial dml|svc_|segregar a credencial"),
    ("Containers e imagens", r"docker|cont[êe]iner|container|imagem|trivy"),
    ("Contratos de eventos (schema)", r"json schema|schema registry|contrato"),
    ("Telas e interface", r"tela|front-?end|interface web|responsiv|acessibilidade|modo escuro"),
]

# Conflitos revisados à mão: (grupo, id) -> (com quem, observação)
C = {}


def conflito(ids, com, obs):
    for g, i in ids:
        C[(g, i)] = (com, obs)


INF = "Infraestrutura (documento geral)"
conflito([(INF, "RNF-17"), ("Autenticação", "RNF-03")], "Infraestrutura × Autenticação",
         "Refresh token: o documento geral diz 8 horas; Autenticação implementa 7 dias (604800 s).")
conflito([(INF, "INF-06")], "Infraestrutura × Banco de Dados",
         "INF-06 pede PostgreSQL 16; o README da Infra e o BDSD usam PostgreSQL 17.")
conflito([(INF, "RFI-09.3"), ("Fornecimento e Produtos", "RNF-05"), ("Pedidos", "RNF-05"), ("Negociação", "RNF-11"),
          ("Banco de Dados", "RNF-002"), ("Banco de Dados", "RF-001")],
         "Infraestrutura × Banco de Dados × serviços",
         "Organização do banco: 1 schema por serviço (RFI-09.3, D-02, Fornecimento, Pedidos, Demanda) × modelo único no schema public (README da Infra, BDSD) × BDSD v1.1 (09/12): banco compartilhado com permissões por serviço, mas o script de permissões da Infra libera todo o public a todos (reteste do CA-050).")
conflito([(INF, "RF-17"), (INF, "RNF-05")], "Infraestrutura × todos os serviços",
         "Saúde: RF-17 pede GET /health com {\"status\":\"UP\"}; RNF-05 pede /health/live e /health/ready; os serviços usam /health e /health/ready.")
conflito([(INF, "RF-13"), (INF, "RFI-05"), (INF, "SW-08"), ("Fornecimento e Produtos", "RNF-15"),
          ("Fornecimento e Produtos", "RNF-16"), ("Fornecimento e Produtos", "RNF-17"), ("Fornecimento e Produtos", "RNF-18"),
          ("Logística", "RF-17")],
         "Infraestrutura × UX/UI × Fornecimento × Logística",
         "Frontend: o documento geral pede 7 frontends em React/Vite, um por domínio; Fornecimento e Logística especificam telas próprias; a AWS publica um portal único do UX/UI.")
conflito([(INF, "RF-01"), ("Autenticação", "RF-07")], "Infraestrutura × Autenticação",
         "Cadastro de empresa: RF-01 pede POST /api/v1/usuarios/empresas e evento empresa_cadastrada; Autenticação cadastra Tenant em outra rota (/api/v1/tenants).")
conflito([(INF, "RF-02.2"), ("Autenticação", "RF-02")], "Infraestrutura × Autenticação × serviços",
         "Perfis: o documento geral fala em comprador, fornecedor, transportadora e admin; Autenticação usa escopos BUYER, SUPPLIER, CARRIER e TENANT_ADMIN. Na AWS, sem escopo escolhido, Demanda responde 401 e os demais 403.")
conflito([("Fornecimento e Produtos", "RF-01")], "Fornecimento × Autenticação",
         "Fornecimento diz que o comprador pode cadastrar produto; Autenticação decidiu (D-34, D-5) não dar produtos:criar ao comprador.")
conflito([(INF, "RF-06"), ("Mercado", "RF-08"), ("Mercado", "RF-09")], "Infraestrutura × Mercado",
         "Cruzamento: RF-06 pede match automático de demanda e oferta em até 5 s; o Mercado define que o serviço nunca forma pares sozinho (o comprador escolhe a oferta).")
conflito([(INF, "RF-07"), ("Mercado", "RF-06"), ("Mercado", "RF-10")], "Infraestrutura × Mercado",
         "Tipo de negociação: RF-07 manda 1×1 = venda direta, 1×N = leilão direto, N×1 = leilão reverso (D-10, ainda aberta); o Mercado usa sugestão de leilão por lote e não tem leilão reverso.")
conflito([(INF, "RF-08"), ("Negociação", "RF-05"), ("Negociação", "RF-06")], "Infraestrutura × Negociação",
         "Lances: RF-08 diz lance baixo → 409 e, no leilão reverso, vence o menor; a Negociação responde 422 LANCE_INSUFICIENTE, exige incremento mínimo, rateia o lance vencedor e não tem leilão reverso.")
conflito([(INF, "RF-09"), ("Pedidos", "RF-02"), ("Pedidos", "RF-04")], "Infraestrutura × Pedidos",
         "Criação do pedido: RF-09 pede exatamente 1 pedido por negociação, criado em negociacao_fechada; Pedidos cria pedidos temporários antes do fechamento, um por (negociação, fornecimento).")
conflito([(INF, "CT-E09"), (INF, "CT-E08")], "Infraestrutura × todos os grupos",
         "Catálogo de eventos: CT-E09 exige exatamente 15 tópicos; os grupos usam pelo menos 12 eventos fora do catálogo (produto_atualizado, produto_excluido, fornecimento_atualizado, demanda_cancelada, pedido_temporario_solicitado, reserva_estoque_recusada, quantidade_reservada, entrega_concluida, rastreio_atualizado, pedido_cancelado, entre outros).")
conflito([("Logística", "RF-10")], "Logística × Pedidos",
         "Cancelamento do pedido: a Logística consome pedido_cancelado, mas nenhum serviço publica esse evento (Pedidos não tem).")
conflito([("Fornecimento e Produtos", "RF-14")], "Fornecimento × Pedidos × Infraestrutura",
         "Reserva: Fornecimento reserva ao consumir a criação do pedido e publica quantidade_reservada, que ninguém consome; Pedidos confirma a reserva por estoque_atualizado. O catálogo diz que pedido_criado só é consumido pela Logística.")
conflito([(INF, "RNF-12")], "Infraestrutura × Compra e Demanda",
         "Serviços sem estado em memória: o Demanda ainda tem armazenamento em memória como alternativa; na AWS, listar e criar demanda dá erro 500.")

# Duplicados de acordo revisados à mão (mesmo requisito em dois lugares, sem contradição)
D = {}


def dup(ids, com, obs):
    for g, i in ids:
        D[(g, i)] = (com, obs)


dup([(INF, "RF-05.1"), ("Compra e Demanda", "RF-01")], "Infraestrutura × Compra e Demanda", "Criar demanda pontual.")
dup([(INF, "RF-05.2"), ("Compra e Demanda", "RF-04")], "Infraestrutura × Compra e Demanda", "Demanda recorrente com frequência em segundos.")
dup([(INF, "RF-10"), ("Pedidos", "RF-06"), ("Pedidos", "RF-07")], "Infraestrutura × Pedidos", "Estados do pedido CRIADO → AGUARDANDO_FRETE → FRETE_SELECIONADO → ENTREGUE/CANCELADO.")
dup([(INF, "RF-11.1"), ("Logística", "RF-01")], "Infraestrutura × Logística", "Abrir a solicitação de frete a partir do pedido.")
dup([(INF, "RF-11.2"), ("Transportadoras", "RF-01"), ("Logística", "RF-02")], "Infraestrutura × Logística/Transportadoras", "Cotações automáticas das transportadoras.")
dup([(INF, "RF-12"), ("Logística", "RF-06"), ("Logística", "RF-07"), ("Logística", "RF-08")], "Infraestrutura × Logística",
    "Escolha do frete: menor preço e desempate por prazo; a Logística acrescenta desempates (pontualidade, ordem alfabética), sem contradizer.")
dup([(INF, "RF-03"), ("Fornecimento e Produtos", "RF-02"), ("Fornecimento e Produtos", "RF-06")], "Infraestrutura × Fornecimento", "Catálogo de produtos e evento produto_cadastrado.")
dup([(INF, "RF-04"), ("Fornecimento e Produtos", "RF-09"), ("Fornecimento e Produtos", "RF-13"), ("Fornecimento e Produtos", "RF-15")],
    "Infraestrutura × Fornecimento", "Ofertas, estoque e estoque_atualizado.")
dup([(INF, "RF-02.1"), ("Autenticação", "RF-10"), ("Autenticação", "RNF-01")], "Infraestrutura × Autenticação", "Usuários com senha em hash (Argon2) e suspensão que impede login.")
dup([(INF, "RF-16")], "Infraestrutura", "Swagger/OpenAPI em todos os serviços.")


def main():
    reqs = list(csv.DictReader(ENTRADA.open(encoding="utf-8")))
    por_tema = defaultdict(set)
    temas_req = {}
    for r in reqs:
        txt = f"{r['requisito']} {r['criterio']}".lower()
        ts = [n for n, rx in TEMAS if re.search(rx, txt)]
        temas_req[(r["grupo"], r["id"])] = ts
        for t in ts:
            por_tema[t].add(r["grupo"])

    out = []
    for r in reqs:
        k = (r["grupo"], r["id"])
        ts = temas_req[k]
        if k in C:
            rel, com, obs = "CONFLITO", *C[k]
        elif k in D:
            rel, com, obs = "DUPLICADO DE ACORDO", *D[k]
        elif r["tipo"] == "interface":
            rel, com, obs = "EXCLUSIVO", "", "Requisito de tela do portal UX/UI."
        elif r["tipo"] == "regra de negócio":
            rel, com, obs = "EXCLUSIVO", "", "Regra interna do serviço."
        elif ts and len(por_tema[ts[0]]) > 1:
            outros = sorted(por_tema[ts[0]] - {r["grupo"]})
            rel = "DUPLICADO DE ACORDO"
            com = ", ".join(outros[:6]) + (" e outros" if len(outros) > 6 else "")
            obs = f"Tema transversal: {ts[0]}. Mesmo objetivo em vários grupos; os critérios variam em detalhe, sem contradição encontrada."
        else:
            rel, com, obs = "EXCLUSIVO", "", ""
        out.append({**r, "tema": "; ".join(ts), "relacao": rel, "com_quem": com, "observacao": obs})

    with SAIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    from collections import Counter
    print(Counter(x["relacao"] for x in out))
    falt = [k for k in list(C) + list(D) if k not in {(x["grupo"], x["id"]) for x in out}]
    print("ids da revisão manual não encontrados no inventário:", falt)


if __name__ == "__main__":
    main()
