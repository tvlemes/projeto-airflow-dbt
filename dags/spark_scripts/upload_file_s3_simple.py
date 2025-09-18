from pyspark.sql.types import *
import pyspark.sql.functions as fn
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from pyspark.sql import SparkSession

spark = (SparkSession.builder
         .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
         .config("spark.hadoop.fs.s3a.access.key", "admin")
         .config("spark.hadoop.fs.s3a.secret.key", 12345678)
         .config("spark.hadoop.fs.s3a.path.style.access", True)
         .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
         .config("spark.hadoop.fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider")
         .getOrCreate()
        )

schema = ArrayType(
                   StructType([
                               StructField('cliente_id', IntegerType(), True),
                               StructField('nome', StringType(), True),
                               StructField('email', StringType(), True),
                               StructField('cidade', StringType(), True),
                               StructField('estado', StringType(), True)
                              ])
                  )
files = ["clientes.csv", "fornecedores.csv", "produtos.csv", "regioes.csv", "vendas.csv"]
bucket = "bronze"

local_path = f"/usr/local/airflow/storage/clientes.csv"
df = spark.read.option("header", True).csv(local_path)
df.write.mode("overwrite").save(f"s3a://{bucket}/clientes.csv")