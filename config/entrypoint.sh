#!/usr/bin/env bash
set -e

AIRFLOW_HOME="/usr/local/airflow"
export AIRFLOW_HOME

echo "==> Inicializando banco de dados do Airflow..."
airflow db migrate #init
airflow db reset -y
airflow db migrate #init

echo "==> Criando usuário admin..."
airflow users create \
    --username admin \
    --password admin \
    --firstname Admin \
    --lastname Admin \
    --role Admin \
    --email contatothiagolemes@gmail.com || true

echo "==> Importando conexões e variáveis..."
airflow connections import ${AIRFLOW_HOME}/config/connections.json || true
airflow variables import ${AIRFLOW_HOME}/config/variables.json || true

echo "==> Iniciando o scheduler e o webserver..."
exec airflow standalone
airflow scheduler & airflow webserver

