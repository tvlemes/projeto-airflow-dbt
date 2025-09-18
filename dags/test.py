import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
import pandas as pd
import psycopg2
import boto3
from io import BytesIO

def extract_from_minio(**context):
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",
        aws_access_key_id="admin",
        aws_secret_access_key=12345678
    )
    obj = s3.get_object(Bucket="raw", Key="dados.csv")
    df = pd.read_csv(BytesIO(obj['Body'].read()))
    print(f"[INFO] Extraídas {len(df)} linhas do MinIO.")
    return df.to_json()

def transform_data(**context):
    df = pd.read_json(context['ti'].xcom_pull(task_ids="extract"))
    df['valor'] = df['valor'] * 23
    print(f"[INFO] Transformação concluída. Total de linhas: {len(df)}")
    return df.to_json()

def load_to_postgres(**context):
    df = pd.read_json(context['ti'].xcom_pull(task_ids="transform"))
    conn = psycopg2.connect(
        dbname="test",
        user="airflow",
        password="airflow",
        host="postgres"
    )
    cur = conn.cursor()
    for _, row in df.iterrows():
        cur.execute(
            "INSERT INTO table_test (id, valor) VALUES (%s, %s)",
            (int(row['id']), float(row['valor']))
        )
    conn.commit()
    cur.close()
    conn.close()
    print(f"[INFO] Carregamento concluído. {len(df)} linhas inseridas no Postgres.")

with DAG(
    dag_id="etl_minio_to_postgres",
    start_date=pendulum.datetime(2025, 9, 15, 19, 47, tz="America/Araguaina"),
    schedule_interval="47 19 * * *",  # Airflow 2.x usa schedule_interval
    catchup=False,
    tags=["etl", "minio", "postgres"],
) as dag:
    extract = PythonOperator(task_id="extract", python_callable=extract_from_minio)
    transform = PythonOperator(task_id="transform", python_callable=transform_data)
    load = PythonOperator(task_id="load", python_callable=load_to_postgres)

    extract >> transform >> load
