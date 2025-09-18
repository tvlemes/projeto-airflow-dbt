import os
import pendulum
from datetime import datetime
from airflow import DAG
from airflow.models import Variable
from airflow.operators.empty import EmptyOperator  # substitui DummyOperator no Airflow 2.x
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
import pendulum
from airflow.operators.python_operator import PythonOperator

from spark_scripts.move_s3_boto import local_to_minio, move_local_file # script para mover para o S3

os.environ["JAVA_HOME"] = Variable.get('JAVA_HOME')

default_args = {
    'owner': 'Thiago',
    'start_date': datetime(2025, 9, 16)
}

with DAG(
    dag_id='dag_upload_files_s3_hook',
    default_args=default_args,
    start_date=pendulum.datetime(2025, 9, 16, 8, 0, tz="America/Araguaina"),
    schedule_interval="0 8 * * *",  # corrigido
    catchup=False,
    tags=["etl", "minio", "postgres"],
) as dag:
    
    dag_start = EmptyOperator(task_id='start_dag')

    movie_review_to_s3_stage = PythonOperator(
            task_id='movie_review_to_s3_stage',
            python_callable=local_to_minio,
            op_kwargs={
                'bucket_name': 'bronze'
            },
        )
    
    movie_review_remove_local = PythonOperator(
        task_id='movie_review_remove_local',
        python_callable=move_local_file,
    )

    dag_finish = EmptyOperator(task_id='finish_dag')

    dag_start >> movie_review_to_s3_stage >> movie_review_remove_local >> dag_finish