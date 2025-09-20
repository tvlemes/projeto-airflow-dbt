import os

# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "postgres"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "airflow_dbt"),
    "user": os.getenv("DB_USER", "airflow"),
    "password": os.getenv("DB_PASS", "airflow")
}