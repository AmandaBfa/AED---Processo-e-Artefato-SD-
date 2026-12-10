# Vídeo de demonstração: portal + back-end (10/12/2026)

Gravado pelo Claude (agente de IA) com o script `qa-diario/video_demo.py`, no ambiente de integração da AWS.

- Narração: voz Thalita pt-BR (Microsoft, via edge-tts), falas escritas em português natural. As requisições de cada etapa ficam destacadas em amarelo com ▶ no painel.
- Esquerda: o portal. Direita: cada requisição real ao back-end (origem `teste` = chamada do script; `portal` = chamada feita pelo navegador), com status e tempo. Embaixo: o que está sendo testado e o resultado.
- Cada microsserviço tem pelo menos 2 provas. A comunicação entre serviços é provada pelos IDs: fornecimento → produto, negociação no Mercado e na Negociação, pedido → negociação + fornecimento, solicitação de frete → pedido, entrega → transportadora.
- Escrita real: 1 demanda QA-AUTO criada, lida de volta após novo login (gravada no banco) e cancelada no fim. Registro em `qa-diario/log-dados-criados.jsonl`.
- Observação: na vitrine do produto, o portal mostra "Produto não encontrado" para um produto que existe na API de Produtos (ver tela e painel).
- Limite: banco e Redpanda ficam em rede privada da AWS; não aparecem diretamente no vídeo.

Arquivos: `demo-portal-b2b-frontend-backend.mp4`, `prints/` (um print por etapa), `roteiro.json` (legendas com horário).

- Versão alternativa com narração da ElevenLabs (voz "Juliana", modelo eleven_multilingual_v2, 1.962 créditos): `demo-portal-b2b-frontend-backend-elevenlabs.mp4`. Mesmas imagens, só o áudio muda.
