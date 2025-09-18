import os
import pendulum
from datetime import datetime
from airflow import DAG
from airflow.models import Variable
from airflow.operators.empty import EmptyOperator  # substitui DummyOperator no Airflow 2.x
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
import pendulum

# os.environ["JAVA_HOME"] = Variable.get('JAVA_HOME')
os.environ["JAVA_HOME"] = Variable.get('JAVA_HOME')

default_args = {
    'owner': 'Thiago',
    'start_date': datetime(2025, 9, 16)
}

with DAG(
    dag_id='dag_upload_files_s3_simple',
    default_args=default_args,
    start_date=pendulum.datetime(2025, 9, 16, 8, 0, tz="America/Araguaina"),
    schedule_interval="0 8 * * *",  # corrigido
    catchup=False,
    tags=["etl", "minio", "postgres", "dbt"],
) as dag:

    start_dag = EmptyOperator(task_id='start_dag')

    upload_files = SparkSubmitOperator(
        task_id='upload_files_s3',
        conn_id='spark_local',
        application='/usr/local/airflow/dags/spark_scripts/upload_files_s3_simple.py',
        jars='/usr/local/airflow/jars/aws-java-sdk-dynamodb-1.11.534.jar,\
                                /usr/local/airflow/jars/aws-java-sdk-core-1.11.534.jar,\
                                /usr/local/airflow/jars/aws-java-sdk-s3-1.11.534.jar,\
                                /usr/local/airflow/jars/hadoop-aws-3.2.2.jar,\
                                /usr/local/airflow/jars/postgresql-42.3.3.jar'.replace(' ', ''),
        dag=dag
    )

    dag_finish = EmptyOperator(task_id='dag_finish')

    start_dag >> upload_files >> dag_finish