-- models/raw/produtos.sql
select 
    coalesce(nome_produto, 'Não informado') as nome_produto,
    coalesce(categoria, 'Não informado') as categoria,
    coalesce(preco, 0.00) as preco,
    coalesce(id_fornecedor, 0) as id_fornecedor
from {{ source('public', 'produto') }}
