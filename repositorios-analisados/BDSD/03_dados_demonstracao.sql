-- Somente em instalação isolada de demonstração, após a carga dos perfis.
-- Todos os dados são fictícios. O marcador de senha não permite login.
BEGIN;
SET LOCAL TIME ZONE 'UTC';
INSERT INTO public.empresa (id, razao_social, nome_fantasia, cnpj, email, telefone, senha_hash) VALUES
('10000000-0000-4000-8000-000000000001', 'Compradora Exemplo B2B', NULL, '00000000000001', 'compradora@b2b.test', '62900000001', 'FICTICIO_NAO_UTILIZAVEL_PARA_LOGIN'),
('10000000-0000-4000-8000-000000000002', 'Fornecedora Exemplo B2B', NULL, '00000000000002', 'fornecedora@b2b.test', '62900000002', 'FICTICIO_NAO_UTILIZAVEL_PARA_LOGIN'),
('10000000-0000-4000-8000-000000000003', 'Transportadora Exemplo B2B', NULL, '00000000000003', 'transportadora@b2b.test', '62900000003', 'FICTICIO_NAO_UTILIZAVEL_PARA_LOGIN');
INSERT INTO public.empresa_perfil (empresa_id, perfil_id)
SELECT e.id, p.id FROM public.empresa e JOIN public.perfil p ON
    (e.email = 'compradora@b2b.test' AND p.nome IN ('COMPRADOR','FORNECEDOR')) OR
    (e.email = 'fornecedora@b2b.test' AND p.nome = 'FORNECEDOR') OR
    (e.email = 'transportadora@b2b.test' AND p.nome = 'TRANSPORTADORA');
INSERT INTO public.endereco (id, empresa_id, tipo, logradouro, numero, bairro, cidade, estado, cep) VALUES
('20000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000002','ORIGEM','Rua Exemplo','10','Centro','Goiânia','GO','74000001'),
('20000000-0000-4000-8000-000000000002','10000000-0000-4000-8000-000000000001','DESTINO','Avenida Exemplo','20','Centro','Anápolis','GO','75000001');
INSERT INTO public.categoria_produto (id, nome) VALUES
('30000000-0000-4000-8000-000000000001', 'Categoria de demonstração');
INSERT INTO public.produto (id, categoria_id, nome, unidade_medida) VALUES
('40000000-0000-4000-8000-000000000001','30000000-0000-4000-8000-000000000001','Produto de demonstração','UNIDADE');
INSERT INTO public.processo_negociacao (id, produto_id, modo) VALUES
('50000000-0000-4000-8000-000000000001','40000000-0000-4000-8000-000000000001','DIRETA');
INSERT INTO public.fornecimento (id, negociacao_id, fornecedor_id, produto_id, preco_unitario, quantidade_disponivel) VALUES
('60000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000002','40000000-0000-4000-8000-000000000001',10.1234,100);
INSERT INTO public.demanda (id, comprador_id, produto_id, quantidade_desejada) VALUES
('70000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000001','40000000-0000-4000-8000-000000000001',5);
INSERT INTO public.pedido (id, negociacao_id, comprador_id, fornecedor_id, produto_id, quantidade, valor_unitario, valor_total, endereco_destino_id) VALUES
('80000000-0000-4000-8000-000000000001','50000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000002','40000000-0000-4000-8000-000000000001',5,10.1234,50.6170,'20000000-0000-4000-8000-000000000002');
INSERT INTO public.transportadora (id, empresa_id, modal_transporte) VALUES
('90000000-0000-4000-8000-000000000001','10000000-0000-4000-8000-000000000003','RODOVIARIO');
INSERT INTO public.solicitacao_frete (id, pedido_id, origem_id, destino_id) VALUES
('a0000000-0000-4000-8000-000000000001','80000000-0000-4000-8000-000000000001','20000000-0000-4000-8000-000000000001','20000000-0000-4000-8000-000000000002');
INSERT INTO public.cotacao_frete (id, solicitacao_frete_id, transportadora_id, valor_frete, prazo_entrega_dias) VALUES
('b0000000-0000-4000-8000-000000000001','a0000000-0000-4000-8000-000000000001','90000000-0000-4000-8000-000000000001',9.0000,2),
('b0000000-0000-4000-8000-000000000002','a0000000-0000-4000-8000-000000000001','90000000-0000-4000-8000-000000000001',8.0000,3);
UPDATE public.demanda SET
    fornecedor_id='10000000-0000-4000-8000-000000000002',
    fornecimento_id='60000000-0000-4000-8000-000000000001',
    solicitacao_frete_id='a0000000-0000-4000-8000-000000000001',
    frete_selecionado_id='b0000000-0000-4000-8000-000000000002',
    preco_final=10.1234, valor_total=50.6170, valor_frete=8.0000
WHERE id='70000000-0000-4000-8000-000000000001';
COMMIT;
