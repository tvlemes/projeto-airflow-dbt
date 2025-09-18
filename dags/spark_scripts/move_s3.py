import shutil
import glob
from airflow.hooks.S3_hook import S3Hook

def local_to_s3(bucket_name, filepath='./dags/clientes.csv'):
    s3 = S3Hook()

    for f in glob.glob(filepath):
        key = 'bronze/'+f.split('/')[-1]
        s3.load_file(
            filename=f, 
            bucket_name=bucket_name,
            replace=True, 
            key=key)

def remove_local_file(filepath='./storage/success/clientes.csv'):
    files = glob.glob(filepath)
    for f in files:
        shutil.move(f, './storage/success/')
        print(f"🗑️ Arquivo local removido: {f}")