from connect_postgres import get_engine
import pandas as pd
from sqlalchemy import create_engine
from .variables import DB_CONFIG

# --- CONECTA E OBTÉM METADADOS ---
def get_db_structure():
    try:
        db_url = f"postgresql+psycopg2://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['dbname']}"
        engine = create_engine(db_url)
        conn = engine.connect()

        result = conn.exec_driver_sql("""
            SELECT table_schema, table_name, column_name, data_type
            FROM information_schema.columns
            WHERE table_schema NOT IN ('information_schema', 'pg_catalog')
            ORDER BY table_schema, table_name, ordinal_position;
        """)

        df = pd.DataFrame(result, columns=["schema", "table", "column", "data_type"])
        print("✅ Schema do Banco de Dados carrregado com sucesso!")
        return df
    except Exception as e:
        print("❌ Erro de conexão com o banco de dados:")
        print(e)