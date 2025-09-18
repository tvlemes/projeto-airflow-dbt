-- ============================================
-- CRIAÇÃO DO BANCO DE DADOS
-- ============================================
DROP DATABASE IF EXISTS airflow_dbt;
CREATE DATABASE airflow_dbt;

\c airflow_dbt;

-- ========================
-- DROPAR TABELAS SE EXISTIREM
-- ========================
DROP TABLE IF EXISTS venda CASCADE;
DROP TABLE IF EXISTS produto CASCADE;
DROP TABLE IF EXISTS fornecedor CASCADE;
DROP TABLE IF EXISTS cliente CASCADE;
DROP TABLE IF EXISTS regiao CASCADE;

-- ========================
-- TABELA REGIÕES
-- ========================
CREATE TABLE regiao (
    id_regiao SERIAL PRIMARY KEY,
    nome_regiao VARCHAR(50) NOT NULL
);

INSERT INTO regiao (nome_regiao) VALUES
('Norte'),
('Nordeste Ocidental'),
('Nordeste Oriental'),
('Centro-Oeste'),
('Leste Setentrional'),
('Leste Meridional'),
('Sul');

-- ========================
-- TABELA CLIENTES
-- ========================
CREATE TABLE cliente (
    id_cliente SERIAL PRIMARY KEY,
    nome_cliente VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    telefone VARCHAR(20),
    cidade VARCHAR(50),
    estado VARCHAR(2),
    id_regiao INT REFERENCES regiao(id_regiao)
);

INSERT INTO cliente (nome_cliente, email, telefone, cidade, estado, id_regiao)
SELECT
    'Cliente ' || i,
    CASE WHEN random() > 0.2 THEN 'cliente' || i || '@email.com' ELSE NULL END,
    CASE WHEN random() > 0.4 THEN
        '+55 (' || LPAD((10 + (i % 90))::TEXT, 2, '0') || ') 9 ' ||
        LPAD(((i * 1234) % 10000)::TEXT, 4, '0') || '-' ||
        LPAD(((i * 4321) % 10000)::TEXT, 4, '0')
    ELSE NULL END,
    CASE WHEN random() > 0.3 THEN 'Cidade ' || (i % 10) ELSE NULL END,
    CASE WHEN random() > 0.4 THEN LPAD((i % 27)::TEXT, 2, '0') ELSE NULL END,
    (i % 7) + 1
FROM generate_series(1, 50) s(i);

-- ========================
-- TABELA FORNECEDORES
-- ========================
CREATE TABLE fornecedor (
    id_fornecedor SERIAL PRIMARY KEY,
    nome_fornecedor VARCHAR(100) NOT NULL,
    cnpj VARCHAR(20),
    contato VARCHAR(50),
    cidade VARCHAR(50),
    estado VARCHAR(2),
    id_regiao INT REFERENCES regiao(id_regiao)
);

INSERT INTO fornecedor (nome_fornecedor, cnpj, contato, cidade, estado, id_regiao)
SELECT
    'Fornecedor ' || i,
    CASE WHEN random() > 0.5 THEN '00.000.' || LPAD(i::TEXT, 3, '0') || '/0001-00' ELSE NULL END,
    CASE WHEN random() > 0.5 THEN 'Contato ' || i ELSE NULL END,
    CASE WHEN random() > 0.4 THEN 'Cidade ' || (i % 10) ELSE NULL END,
    CASE WHEN random() > 0.6 THEN LPAD((i % 27)::TEXT, 2, '0') ELSE NULL END,
    (i % 7) + 1
FROM generate_series(1, 30) s(i);

-- ========================
-- TABELA PRODUTOS
-- ========================
CREATE TABLE produto (
    id_produto SERIAL PRIMARY KEY,
    nome_produto VARCHAR(100) NOT NULL,
    categoria VARCHAR(50),
    preco NUMERIC(10,2),
    id_fornecedor INT REFERENCES fornecedor(id_fornecedor)
);

INSERT INTO produto (nome_produto, categoria, preco, id_fornecedor)
SELECT
    'Produto ' || i,
    CASE WHEN random() > 0.3 THEN
        (ARRAY['Eletrônicos','Roupas','Brinquedos','Alimentos','Móveis','Beleza'])[floor(random()*6+1)]
    ELSE NULL END,
    ROUND(((random() * 500) + 10)::NUMERIC, 2),
    (i % 30) + 1
FROM generate_series(1, 100) s(i);

-- ========================
-- TABELA VENDAS
-- ========================
CREATE TABLE venda (
    id_venda SERIAL PRIMARY KEY,
    id_cliente INT REFERENCES cliente(id_cliente),
    id_produto INT REFERENCES produto(id_produto),
    quantidade INT,
    data_venda DATE,
    desconto NUMERIC(5,2)
);

INSERT INTO venda (id_cliente, id_produto, quantidade, data_venda, desconto)
SELECT
    (random()*49 + 1)::INT,
    (random()*99 + 1)::INT,
    (random()*5 + 1)::INT,
    CASE WHEN random() > 0.15 THEN CURRENT_DATE - (random()*365)::INT ELSE NULL END,
    CASE WHEN random() > 0.5 THEN ROUND((random()*15)::NUMERIC, 2) ELSE NULL END
FROM generate_series(1, 300);
