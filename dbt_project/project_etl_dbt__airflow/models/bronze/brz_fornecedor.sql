-- models/raw/fornecedores.sql
select 
    coalesce(nome_fornecedor, 'Não informado') as nome_fornecedor,
    coalesce(cnpj, 'Não informado') as cnpj,
    coalesce(contato, 'Não informado') as contato,
    coalesce(cidade, 'Não informado') as cidade,
    coalesce(estado, 'Não informado') as estado,
    coalesce(id_regiao, 0) as id_regiao
from {{ source('public', 'fornecedor') }}
