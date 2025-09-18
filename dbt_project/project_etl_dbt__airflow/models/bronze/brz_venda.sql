-- models/raw/vendas.sql
select 
    coalesce(id_cliente, 0) as id_cliente,
    coalesce(id_produto, 0) as id_produto,
    coalesce(quantidade, 0) as quantidade,
    coalesce(data_venda, '01/01/1900') as data_venda,
    coalesce(desconto, 0.00) as desconto
from {{ source('public', 'venda') }}
