* Preenchendo campos com valores nulos

select * 
    coalesce(nome, 'Não informado') as nome,
    coalesce(email, 'Não informado') as email,
    coalesce(cidade, 'Não informado') as cidade,
    coalesce(idade, 'Não informado') as idade,
from {{ source('public', 'cliente') }} 

------------------------------------------------------
* Dropando tabelas em cascata

DROP TABLE IF EXISTS venda CASCADE;
DROP TABLE IF EXISTS produto CASCADE;
DROP TABLE IF EXISTS cliente CASCADE;
DROP TABLE IF EXISTS fornecedor CASCADE;

------------------------------------------------------
* Comandos uteis de SQL no Postgres

** Rodando o scrip .sql
psql -U postgres
\i caminho/para/seu_arquivo.sql

** Acessando o BD airflow_dbt
psql -U airflow -d airflow_dbt
ou dentro do prompt SQL
\c airflow_dbt

** Sair do prompt SQL
\q

------------------------------------------------------

* Comandos do DBT

dbt run # Executa todos os modelos
dbt test # Roda testes definidos nos schema.yml
dbt seed # Carrega arquivos CSV da pasta seeds para o banco
dbt debug # Verifica conexão e ambiente
dbt docs generate # Gera a documentação em HTML
dbt docs serve # Abre um servidor local para visualizar a documentação
dbt build # Executa run + test + seed + snapshot (pipeline completo)

* Comandos para criar os schemas dev e prod de acordo configurado no profile.yml
dbt run --target dev, ele vai criar no schema dev.
dbt run --target prod, ele vai criar no schema prod.

* Comando para criar os schemas dev e prod selecionando somente o models bronze
dbt run --target dev --select models/bronze