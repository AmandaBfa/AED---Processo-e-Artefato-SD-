# Registro de falhas — Frontend do Portal B2B (UX/UI)

Rodada de 29/11/2026. Endereço avaliado: https://portal-b2b-ui-ux-public.vercel.app/. Responsável pela correção: grupo de UX/UI. Situação de todas: **aberta**.

| ID | Prioridade | Falha | Critério ou caso |
|---|---|---|---|
| F-01 | Baixa | O endereço antigo do Vercel ainda mostra o protótipo | Publicação |
| F-02 | Alta | Critérios de Fornecimentos descrevem a versão antiga da tela | UX-FOR-01, UX-FOR-02, UX-FOR-05 |
| F-03 | Média | O administrador da empresa não acessa Fornecimentos | IMP-05 |
| F-04 | Média | Contraste insuficiente no texto do card selecionado | UX-GLB-10 |
| F-05 | Média | Rolagem lateral na negociação em celular de 320 px | UX-GLB-11 |
| F-06 | Baixa | Oferta com preço zero não aparece como fora da vitrine | IMP-03 |
| F-07 | Baixa | O mapa depende de um serviço de internet externo | Observação |

---

## F-01 — O endereço antigo do Vercel ainda mostra o protótipo

- **Prioridade:** Baixa
- **Situação:** a versão final está publicada em `https://portal-b2b-ui-ux-public.vercel.app/` e é idêntica à versão do repositório. O endereço antigo, `https://portal-b2b-ui-ux.vercel.app/`, continua no ar com o protótipo de nove telas, e as páginas novas dão 404 nele.
- **Efeito:** quem abrir o link antigo avalia uma versão que não atende aos critérios.
- **Sugestão:** desativar o endereço antigo ou redirecioná-lo para o `-public`, e divulgar só o endereço novo.

## F-02 — Critérios de Fornecimentos descrevem a versão antiga da tela

- **Prioridade:** Alta
- **O que acontece:** a tela de Fornecimentos foi atualizada para seguir a API real, que não tem status de oferta e aceita duas casas decimais. Os critérios ainda pedem indicadores e coluna de status e quantidade com três casas.
- **Efeito:** UX-FOR-01 e UX-FOR-02 ficam com nota 0 e UX-FOR-05 com 0,5, embora a tela esteja correta em relação à API. Resolver recupera 2,5 pontos (conformidade de 94,7% para 98,5%).
- **Sugestão:** atualizar os critérios e os dados de demonstração aprovados para a versão atual da tela.

## F-03 — O administrador da empresa não acessa Fornecimentos

- **Prioridade:** Média
- **Como reproduzir:** escolher o perfil "Administrador da empresa" e abrir Fornecimentos.
- **Esperado:** pela regra nova do professor, o administrador pode tudo o que a empresa pode, inclusive cadastrar e alterar ofertas.
- **Obtido:** a tela pede para trocar para o perfil Fornecedor, e Fornecimentos não aparece no menu do administrador.
- **Evidência:** [`evidencias/F-03-administrador-sem-acesso-fornecimentos.png`](evidencias/F-03-administrador-sem-acesso-fornecimentos.png)
- **Sugestão:** liberar a tela para o administrador ou registrar a decisão de não liberar.

## F-04 — Contraste insuficiente no texto do card selecionado

- **Prioridade:** Média
- **Como reproduzir:** abrir Nova demanda e selecionar "Demanda recorrente".
- **Esperado:** contraste mínimo de 4,5:1 entre texto e fundo (acessibilidade WCAG AA).
- **Obtido:** 4,36:1 no texto "Entregas periódicas…". Surgiu com a troca da cor da marca.
- **Evidência:** [`evidencias/F-04-contraste-card-selecionado.png`](evidencias/F-04-contraste-card-selecionado.png)
- **Sugestão:** escurecer o texto secundário ou clarear o fundo do card selecionado.

## F-05 — Rolagem lateral na negociação em celular de 320 px

- **Prioridade:** Média
- **Como reproduzir:** abrir a negociação NG-2048 numa tela de 320 px de largura.
- **Esperado:** nenhum conteúdo ultrapassa a largura da tela.
- **Obtido:** a página ultrapassa a largura em 15 px e cria rolagem lateral. O teste do próprio grupo de UX/UI acusa o mesmo problema.
- **Evidência:** [`evidencias/F-05-negociacao-320px-rolagem-lateral.png`](evidencias/F-05-negociacao-320px-rolagem-lateral.png)
- **Sugestão:** quebrar a linha ou dar rolagem própria ao bloco que ultrapassa a largura.

## F-06 — Oferta com preço zero não aparece como fora da vitrine

- **Prioridade:** Baixa
- **Como reproduzir:** como Fornecedor, publicar uma oferta com preço 0.
- **Esperado:** pela regra nova do professor, a oferta com preço zero não aparece para compradores; o painel do fornecedor deveria indicar isso.
- **Obtido:** o indicador "Ofertas com estoque" sobe de 7 para 8 e a oferta não recebe nenhuma marca. O cadastro com preço zero e a vitrine dos compradores estão corretos.
- **Evidência:** [`evidencias/F-06-oferta-preco-zero-com-estoque.png`](evidencias/F-06-oferta-preco-zero-com-estoque.png)
- **Sugestão:** contar a oferta com preço zero como fora da vitrine e ajustar o texto do indicador.

## F-07 — O mapa depende de um serviço de internet externo

- **Prioridade:** Baixa (observação)
- **O que acontece:** todas as páginas baixam a biblioteca do mapa de um servidor externo, e o mapa usa imagens de outro serviço na internet.
- **Efeito:** sem conexão, o mapa do rastreamento não aparece. A tela mostra o aviso de mapa indisponível e mantém as informações em texto, como o critério exige.
- **Sugestão:** guardar uma cópia local da biblioteca e carregá-la só na tela de rastreamento.
