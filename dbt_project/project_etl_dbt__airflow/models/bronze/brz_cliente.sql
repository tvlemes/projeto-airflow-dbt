-- models/raw/clientes.sql
select 
    coalesce(nome_cliente, 'Não informado') as nome,
    coalesce(email, 'Não informado') as email,
    coalesce(telefone, 'Não informado') as telefone,
    coalesce(cidade, 'Não informado') as cidade,
    coalesce(estado, 'Não informado') as estado,
    coalesce(id_regiao, 0) as id_regiao
from {{ source('public', 'cliente') }} 
