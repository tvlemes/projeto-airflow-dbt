from pyspark.sql import SparkSession
import os 
from airflow.models import Variable

# os.environ["JAVA_HOME"] = Variable.get('JAVA_HOME', '/usr/lib/jvm/java-11-openjdk')


# Cria sessão Spark configurada para MinIO
spark = (
    SparkSession.builder
    .appName("UploadFilesToMinIO")
    .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
    .config("spark.hadoop.fs.s3a.access.key", "admin")
    .config("spark.hadoop.fs.s3a.secret.key", 12345678)  # precisa ser string
    .config("spark.hadoop.fs.s3a.path.style.access", True)
    .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
    .config("spark.hadoop.fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider")
    .getOrCreate() 
)

# Lista de arquivos locais e destino no MinIO
files = ["clientes.csv", "fornecedores.csv", "produtos.csv", "regioes.csv", "vendas.csv"]
bucket = "bronze"

for file in files:
    local_path = f"/usr/local/airflow/storage/{file}"
    df = spark.read.option("header", True).csv(local_path)
    # salva no MinIO em formato parquet
    df.write.mode("overwrite").parquet(f"s3a://{bucket}/{file.replace('.csv', '')}/")

spark.stop()
