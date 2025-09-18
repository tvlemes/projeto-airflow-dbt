-- ============================================
-- CRIAÇÃO DO BANCO DE DADOS
-- ============================================
-- DROP DATABASE IF EXISTS engenharia_dados_estudo;
-- CREATE DATABASE engenharia_dados_estudo;

-- \c engenharia_dados_estudo;

-- ============================================
-- CRIAÇÃO DAS TABELAS
-- ============================================

-- CLIENTE
DROP TABLE IF EXISTS cliente;
CREATE TABLE cliente (
    id_cliente SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    cidade VARCHAR(50),
    idade INT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- PRODUTO
DROP TABLE IF EXISTS produto;
CREATE TABLE produto (
    id_produto SERIAL PRIMARY KEY,
    nome_produto VARCHAR(100),
    categoria VARCHAR(50),
    preco NUMERIC(10,2),
    estoque INT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- FORNECEDOR
DROP TABLE IF EXISTS fornecedor;
CREATE TABLE fornecedor (
    id_fornecedor SERIAL PRIMARY KEY,
    nome_fornecedor VARCHAR(100),
    cidade VARCHAR(50),
    telefone VARCHAR(20),
    email VARCHAR(100),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- VENDA
DROP TABLE IF EXISTS venda;
CREATE TABLE venda (
    id_venda SERIAL PRIMARY KEY,
    id_cliente INT REFERENCES cliente(id_cliente),
    id_produto INT REFERENCES produto(id_produto),
    quantidade INT,
    valor_total NUMERIC(10,2),
    data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- POPULA AS TABELAS COM DADOS ALEATÓRIOS
-- ============================================

-- CLIENTES (30 registros)
INSERT INTO cliente (nome, email, cidade, idade)
SELECT
    CASE WHEN random() < 0.1 THEN NULL ELSE 'Cliente ' || g END,
    CASE WHEN random() < 0.15 THEN NULL ELSE 'cliente' || g || '@email.com' END,
    CASE WHEN random() < 0.2 THEN NULL ELSE (ARRAY['São Paulo','Rio de Janeiro','Belo Horizonte','Curitiba','Porto Alegre','Salvador'])[floor(random()*6)+1] END,
    CASE WHEN random() < 0.1 THEN NULL ELSE floor(random()*60 + 18)::int END
FROM generate_series(1,30) g;

-- PRODUTOS (100 registros)
INSERT INTO produto (nome_produto, categoria, preco, estoque)
SELECT
    CASE WHEN random() < 0.05 THEN NULL ELSE 'Produto ' || g END,
    CASE WHEN random() < 0.1 THEN NULL ELSE (ARRAY['Eletrônico','Vestuário','Brinquedo','Móvel','Alimento'])[floor(random()*5)+1] END,
    CASE WHEN random() < 0.1 THEN NULL ELSE round((random()*500 + 10)::numeric, 2) END,
    CASE WHEN random() < 0.1 THEN NULL ELSE floor(random()*100)::int END
FROM generate_series(1,100) g;

-- FORNECEDORES (30 registros)
INSERT INTO fornecedor (nome_fornecedor, cidade, telefone, email)
SELECT
    CASE WHEN random() < 0.1 THEN NULL ELSE 'Fornecedor ' || g END,
    CASE WHEN random() < 0.15 THEN NULL ELSE (ARRAY['São Paulo','Rio de Janeiro','Fortaleza','Manaus','Brasília', 'Palmas', 'Goiânia'])[floor(random()*5)+1] END,
    CASE WHEN random() < 0.2 THEN NULL ELSE lpad((floor(random()*10000000000)::bigint)::text, 11, '0') END,
    CASE WHEN random() < 0.15 THEN NULL ELSE 'fornecedor' || g || '@empresa.com' END
FROM generate_series(1,30) g;

-- VENDAS (150 registros)
INSERT INTO venda (id_cliente, id_produto, quantidade, valor_total)
SELECT
    CASE WHEN random() < 0.05 THEN NULL ELSE floor(random()*30 + 1)::int END,
    CASE WHEN random() < 0.05 THEN NULL ELSE floor(random()*100 + 1)::int END,
    CASE WHEN random() < 0.1 THEN NULL ELSE floor(random()*10 + 1)::int END,
    CASE WHEN random() < 0.1 THEN NULL ELSE round((random()*1000 + 20)::numeric, 2) END
FROM generate_series(1,150) g;

-- ============================================
-- VERIFICAÇÃO
-- ============================================
SELECT 'Cliente' AS tabela, COUNT(*) AS registros FROM cliente
UNION ALL
SELECT 'Produto', COUNT(*) FROM produto
UNION ALL
SELECT 'Fornecedor', COUNT(*) FROM fornecedor
UNION ALL
SELECT 'Venda', COUNT(*) FROM venda;
