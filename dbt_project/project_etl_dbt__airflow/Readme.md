<p align="center">
  <img src="../../docs/icon_dbt.webp" alt="Logo do dbt" width="150">
</p>

# Projeto ETL com dbt + PostgreSQL

Este projeto implementa um pipeline de ETL utilizando **dbt** para orquestrar a transformação de dados em um banco **PostgreSQL**.  
A arquitetura segue o conceito de **camadas de dados** (Raw → Bronze → Silver → Gold) e foi pensada para facilitar testes, versionamento e promoção de ambientes (dev/prod).

---
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tvlemes/etl-databricks-connect/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/status-Concluído-green.svg)]()

## 📂 Estrutura do Projeto

├── models/ \
│ ├── raw/ # Modelos que leem diretamente das tabelas/fonte\
│ ├── bronze/ # Modelos com tratamento inicial (tipagem, remoção de nulos)\
│ ├── silver/ # Modelos já normalizados e prontos para consumo analítico\
│ └── gold/ # Modelos agregados e métricas finais (BI, dashboards)\
├── seeds/ # Arquivos CSV para carga inicial (opcional)\
├── dbt_project.yml # Configuração principal do dbt\
├── profiles.yml # Configuração de conexão com o banco (dev/prod)\
├── requirements.txt\
└── .gitignore

---

## 🛠️ Pré-requisitos

- **Python 3.8+**
- **PostgreSQL**
- **dbt-postgres**

Instalação das dependências:

```bash
pip install -r requirements.txt
```

---

```yaml
project_etl_dbt__airflow:
  target: dev
  outputs:
    dev:
      type: postgres
      host: <nome_host>
      user: <nome_usuário>
      password: <senha_postgres>
      port: 5432
      dbname: <nome_banco_dados>
      schema: dev
    prod:
      type: postgres
      host: <nome_host>
      user: <nome_usuário>
      password: <senha_postgres>
      port: 5432
      dbname: <nome_banco_dados>
      schema: prod
```

Dica: Utilize `dbt debug` para validar se a conexão está funcionando corretamente.

--- 

## 🚀 Comandos Principais DBT

✅ Rodar o projeto completo:
```bash
dbt run
```

✅ Rodar apenas um modelo específico:
```bash
dbt run -m bronze_clientes
ou
dbt run --models bronze_clientes
```

✅ Rodar apenas os modelos da camada Bronze:
```bash
dbt run -s models/bronze
ou
dbt run --select models/bronze
```

✅ Rodar para ambiente específico:
```
dbt run --target dev
dbt run --target prod
```

✅ Testar modelos:
```
dbt test
```

✅ Carregar seeds (CSV):
```
dbt seed
```

✅ Gerar e abrir documentação:
```
dbt docs generate
dbt docs serve
```

## 🧹 Tratamento de Nulos
Exemplo de tratamento de valores nulos em modelos da camada Bronze ou Silver:
```sql
select
    id,
    coalesce(nome, 'Não informado') as nome, -- substituí o valor nulo por 'Não informado'
    coalesce(email, 'Não informado') as email,
    coalesce(cidade, 'Não informado') as cidade,
    coalesce(idade, 0) as idade
from {{ source('public', 'cliente') }}
```

## 🗑️ Comandos Úteis SQL no PostgreSQL
```sql 
-- Dropando tabelas em cascata
DROP TABLE IF EXISTS <nome_tabela> CASCADE;
```
### No prompt de comando
```sql
-- Conectando ao banco
psql -U <nome_usuário>
\c <nome_banco_dados>
ou 
psql -U <nome_usuário> -d <nome_banco_dados>

-- Rodando scripts .sql
\i caminho/para/seu_arquivo.sql

-- Saindo do psql
\q

```

## 📄 .gitignore

O projeto ignora automaticamente:

```sql
target/
dbt_packages/
logs/
```

Isso evita que arquivos temporários e pacotes do dbt sejam versionados.

## 📊 Fluxo de Dados

```nginx
Fonte (PostgreSQL) → Raw → Bronze → Silver → Gold → Dashboards/BI

```

## 👨‍💻 Sobre

Autor: Thiago Vilarinho Lemes <br>
Home: https://thiagolemes.netlify.app/ \
LinkedIn: <a href="https://www.linkedin.com/in/thiago-v-lemes-b1232727" target="_blank">Thiago Lemes</a><br>
e-mail: contatothiagolemes@gmail.com | lemes_vilarinho@yahoo.com.br