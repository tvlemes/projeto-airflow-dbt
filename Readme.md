<p align="center">
  <img src="./docs/background.png" alt="Logo do Airflow" width="380" style="margin-right: 20px;">
</p>


# 🚀 Pipeline ETL com Airflow, Spark, MinIO, PostgreSQL, Docker e dbt

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tvlemes/projeto-airflow-dbt/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/status-Desenvolvimento-red.svg)]()

Este repositório implementa uma arquitetura de **ETL moderna** usando Airflow para orquestração, Spark para processamento distribuído, MinIO como data lake (S3-compatible), PostgreSQL como data warehouse e dbt para modelagem de dados e camadas de transformação.

---

## 🏗 Arquitetura

* Airflow agenda e executa o pipeline ETL;
* **Spark** lê arquivos CSV da pasta storage/ e grava em formato Parquet no **MinIO** (s3a://bronze/...);
* **MinIO** funciona como **Data Lake**, armazenando dados brutos e processados;
* **PostgreSQL** recebe os dados tratados para análises e dashboards.
* **dbt** organiza a modelagem de dados na arquitetura medalhão: **Bronze** - são os dados na sua forma bruta, sem normalização, **Siver** - combina tabelas e aplica lógica de negócio, **Gold** - é os dados enriquecidos para criação de views para visualização, views finais para consumo por ferramentas de BI.

---

## ⚙️ Pré-requisitos
* Docker + Docker Compose
* Python 3.11+ 
* dbt-postgres

---

## 🚀 Subindo a Stack
```
docker-compose up -d
```

### Serviços disponíveis:
* Airflow Webserver → http://localhost:8080
* PgAdmin → http://localhost:5050
* MinIO Console → http://localhost:9001

---

## 📌 DAG principal

### A DAG `dag_upload_file_boto.py` faz:
* Lê CSVs da pasta storage/
* Converte para DataFrame Spark
* Salva em s3a://bronze/<nome_tabela>/ no MinIO

## 🧠 dbt – Modelagem de Dados

### Estrutura dos Models:
* bronze/ → são os dados na sua forma bruta, sem normalização.
* silver/ → combina tabelas e aplica lógica de negócio.
* gold/   → é os dados enriquecidos para criação de views para visualização (ex.: vw_funcionarios_regioes).

Comandos principais, esses comandos devem ser executados dentro da pasta `dbt_project → project_etl_dbt_aiflow`:

 ```bash
 # Testar conexão e estrutura do projeto
dbt debug --profiles-dir .

# Rodar todos os modelos
dbt run --profiles-dir .

# Popular tabelas estáticas (seeds)
dbt seed --profiles-dir .

# Rodar testes de qualidade de dados
dbt test --profiles-dir .

# Gerar e abrir documentação interativa
dbt docs generate && dbt docs serve
```
Nesta mesma pasta contém mais comandos.\
<a href="./dbt_project/project_etl_dbt__airflow/">Link para a pasta do DBT</a>

---

## 📜 Boas práticas
* Usar ref() para conectar modelos dentro do dbt.
* Centralizar definições de source() em models/staging/schema.yml.
* Criar testes de not_null e unique em campos chave.
* Nomear modelos de staging com prefixo stg_ e views de reporting com vw_.

---

## 👨‍💻 Sobre

👤 Autor: Thiago Vilarinho Lemes <br>
🏠 Home: https://thiagolemes.netlify.app/ \
🔗 LinkedIn <a href="https://www.linkedin.com/in/thiago-v-lemes-b1232727" target="_blank">Thiago Lemes</a><br>
📄 e-mail:contatothiagolemes@gmail.com | lemes_vilarinho@yahoo.com.br