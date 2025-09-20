from sqlalchemy import create_engine
import psycopg2
from .get_struture import get_db_structure

# --- FUNÇÃO PARA TESTAR CONEXÃO ---
def test_connection():
    try:
        conn = get_db_structure()
        print("✅ Conexão realizada com sucesso!")
        return True
    except psycopg2.OperationalError as e:
        print("❌ Erro de conexão com o banco de dados:")
        print(e)
        return False