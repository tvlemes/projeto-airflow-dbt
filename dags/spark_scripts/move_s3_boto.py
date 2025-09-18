import os
import glob
import shutil
import boto3

file_list  = ["clientes.csv", "fornecedores.csv", "produtos.csv", "regioes.csv", "vendas.csv"]

def local_to_minio(bucket_name, filepath=file_list ):
    # Cliente MinIO via boto3
    s3 = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",  # URL do MinIO
        aws_access_key_id="admin",         # Usuário do MinIO
        aws_secret_access_key=12345678,  # Senha do MinIO
    )
    
    for f in filepath:
        
        local_path = os.path.join("./storage", f)
        key = os.path.basename(f)
        
        if not os.path.exists(local_path):
            print(f"⚠️ Arquivo não encontrado: {local_path}, ignorando.")
            continue

        s3.upload_file(local_path, bucket_name, key)
        print(f"✅ Enviado {f} para s3://{bucket_name}/{key} no MinIO")

def move_local_file(filepath="./storage/*.csv", destination="./storage/success/"):
    os.makedirs(destination, exist_ok=True)
    for f in glob.glob(filepath):
        shutil.move(f, os.path.join(destination, os.path.basename(f)))
        print(f"📦 Arquivo movido para {destination}")
