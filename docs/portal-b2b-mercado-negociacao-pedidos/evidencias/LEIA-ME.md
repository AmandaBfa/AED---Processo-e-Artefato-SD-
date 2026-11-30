# Evidências da rodada com Docker

- `resultados.txt`: CA-56, CA-57 (primeiro cenário), CA-59 e CA-60 da primeira execução do roteiro. As linhas de CA-61 e CA-58 dessa execução falharam por problema do próprio roteiro (semeadura com id repetido e `date +%s%3N`) e foram refeitas.
- `resultados4.txt` e `k6_summary.json`: k6 do CA-58 e conexões do CA-60 depois da correção. `conexoes.txt` tem a amostragem de `pg_stat_activity`.
- `ca61.log`: queda e volta do Redpanda e do PostgreSQL.
- `run_57b.log`: CA-57, segundo cenário, com o backlog da outbox zerado.
- `scripts/`: roteiros usados. Rodam em Linux com Docker Compose e k6; o `shim_date.sh` troca o `date` do uutils por um que aceita `%3N`.
