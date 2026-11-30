# Evidencias do fluxo integrado

- `cenarios.log`: saida dos cenarios do roteiro `validacao/roteiro_integrado.py` do grupo, com os tres servicos reais no kit.
- `kit-saude.txt`: estado do kit completo antes da troca das replicas.
- `scripts/run_integrado3.sh`: cria os topicos que faltam, recria as seis replicas reais e roda os cenarios. `scripts/run_fechar2.sh`: refaz `direta`, `leilao` e `fechar` com o `data_fim` adiantado. `scripts/identity-teste.yml`: emissor de tokens de teste.
- Como repetir: veja `relatorio-final.md`, secao 2.2. O arquivo de ambiente usado tinha as DSNs com as senhas de desenvolvimento que o proprio kit publica (`database/01-init.sql`) e `KAFKA_BOOTSTRAP_SERVERS=rp-0:9092,rp-1:9092,rp-2:9092`.
