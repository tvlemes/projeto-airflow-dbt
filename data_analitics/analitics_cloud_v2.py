import argparse
from util.get_struture import get_db_structure
from util.test_conn import test_connection
from util.inference import llm_client
from util.function_pdf_mkd_req import generate_markdown, generate_pdf, generate_requirements
from util.analyze_str import analyze_structure


# --- PROMPT ---
df = get_db_structure()
prompt = f"""
    Analise a estrutura de banco de dados abaixo, detecte problemas de nomenclatura e inconsistências de tipos,
    e sugira melhorias seguindo boas práticas de modelagem de dados (snake_case, tipos mais adequados). 
    Gere as queries para normalizar os problemas detectados de nomenclatura e inconsistências de tipos. 
    Verifique se há valores nulos nas tabelas e sugira queries sql para normalizar.
    

    Estrutura:
    {df.to_string(index=False)}
"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verifica estrutura do banco e gera relatórios com IA.")
    parser.add_argument("--pdf", action="store_true", help="Gerar relatório em PDF")
    parser.add_argument("--md", action="store_true", help="Gerar relatório em Markdown")
    parser.add_argument("--req", action="store_true", help="Gerar apenas requirements.txt")
    args = parser.parse_args()

    if args.req:
        generate_requirements()
    else:
        if not test_connection():
            print("🚨 Abortando execução. Verifique credenciais ou se o banco está rodando.")
            exit(1)

        df_structure = get_db_structure()
        print("📊 Estrutura do banco encontrada:")
        print(df_structure)

        print("\n🤖 Analisando com IA...")
        feedback = analyze_structure(llm_client, prompt)
        if args.pdf:
            generate_pdf(df_structure, feedback)
        if args.md:
            generate_markdown(df_structure, feedback)

        if not args.pdf and not args.md:
            print("⚠ Nenhum formato escolhido, use --pdf ou --md para gerar relatórios.")

# 🖥️ Como usar
# python analitics_v1.py --pdf         # Gera só o PDF
# python analitics_v1.py --md          # Gera só o Markdown
# python analitics_v1.py --pdf --md    # Gera ambos
# python analitics_v1.py --req         # Gera o requirements.txt

