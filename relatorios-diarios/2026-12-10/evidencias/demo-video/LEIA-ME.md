# Vídeo de demonstração: portal + back-end (10/12/2026, ~20h)

Gravado pelo Claude (agente de IA) com o script `qa-diario/video_demo.py`, no ambiente de integração da AWS, depois do commit `86477f0` do UX/UI (19:02), que integrou Produtos e Fornecimentos ao portal.

- Esquerda: o portal. Direita: cada requisição real ao back-end (`teste` = chamada do script; `portal` = chamada do navegador), com status e tempo. Embaixo: o que está sendo testado e o resultado. As requisições de cada etapa ficam destacadas em amarelo com ▶.
- Narração: ElevenLabs, voz "Juliana" (pt-BR), modelo eleven_multilingual_v2.
- Cada microsserviço tem pelo menos 2 provas. A comunicação entre serviços é provada pelos IDs: fornecimento → produto, negociação no Mercado e na Negociação, pedido → negociação + fornecimento, solicitação de frete → pedido, entrega → transportadora.
- Cena nova: login como vendedor na tela Fornecimentos, que agora mostra "Dados reais do serviço de Fornecimentos".
- Escrita real: 1 demanda QA-AUTO criada, lida de volta após novo login (gravada no banco) e cancelada no fim. Registro em `qa-diario/log-dados-criados.jsonl`.
- Limite: banco e Redpanda ficam em rede privada da AWS; não aparecem diretamente no vídeo.

Arquivos: `demo-portal-b2b-frontend-backend-elevenlabs.mp4`, `prints/` (um print por etapa), `roteiro.json` (legendas e falas com horário).
- Edição: trechos com tela parada e sem narração por mais de 1,2 s foram encurtados (6 min → 3 min). Nenhuma fala nem mudança de tela foi cortada.
