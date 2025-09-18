# dags/etl_minio_to_postgres.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import psycopg2
import boto3
from io import BytesIO

def extract_from_minio(**context):
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9001",
        aws_access_key_id="admin",
        aws_secret_access_key="12345678"
    )
    obj = s3.get_object(Bucket="raw", Key="dados.csv")
    df = pd.read_csv(BytesIO(obj['Body'].read()))
    context['ti'].xcom_push(key='dataframe', value=df.to_json())

def transform_data(**context):
    df = pd.read_json(context['ti'].xcom_pull(key='dataframe'))
    df['valor'] = df['valor'] * 1.1  # Exemplo de transformação
    context['ti'].xcom_push(key='transformed', value=df.to_json())

def load_to_postgres(**context):
    df = pd.read_json(context['ti'].xcom_pull(key='transformed'))
    conn = psycopg2.connect(
        dbname="airflow",
        user="airflow",
        password="airflow",
        host="postgres"
    )
    cur = conn.cursor()
    for _, row in df.iterrows():
        cur.execute("INSERT INTO tabela_teste (id, valor) VALUES (%s, %s)",
                    (row['id'], row['valor']))
    conn.commit()
    cur.close()
    conn.close()

with DAG(
    dag_id="etl_minio_to_postgres",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:
    extract = PythonOperator(task_id="extract", python_callable=extract_from_minio)
    # transform = PythonOperator(task_id="transform", python_callable=transform_data)
    # load = PythonOperator(task_id="load", python_callable=load_to_postgres)

    extract >> transform >> load
