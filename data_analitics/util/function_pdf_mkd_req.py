from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from zoneinfo import ZoneInfo
from reportlab.lib.pagesizes import A4

# --- FUNÇÃO PARA GERAR PDF ---
def generate_pdf(df, feedback, output_file="relatorio_estrutura_bd.pdf"):
    styles = getSampleStyleSheet()
    story = []

    # Pegar data e hora atuais
    agora = datetime.now(ZoneInfo("America/Araguaina"))
    data_hora_formatada = agora.strftime("%d/%m/%Y %H:%M:%S")
    data_hora_nome = agora.strftime("%Y-%m-%d_%H-%M-%S")

    # Nome do arquivo com timestamp
    output_file = f"relatorio_estrutura_bd_{data_hora_nome}.pdf"

    story.append(Paragraph("<b>Relatório de Estrutura do Banco de Dados</b>", styles['Title']))
    story.append(Spacer(1, 12))

    data = [df.columns.to_list()] + df.values.tolist()
    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ]))
    story.append(table)
    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>Análise e Recomendações</b>", styles['Heading2']))
    story.append(Spacer(1, 10))
    story.append(Paragraph(feedback.replace("\n", "<br/>"), styles['BodyText']))

    doc = SimpleDocTemplate(output_file, pagesize=A4)
    doc.build(story)
    print(f"📄 Relatório PDF gerado: {output_file}")


# --- FUNÇÃO PARA GERAR MARKDOWN ---
def generate_markdown(df, feedback, output_file="relatorio_estrutura_bd.md"):
    agora = datetime.now(ZoneInfo("America/Araguaina"))
    data_hora_nome = agora.strftime("%Y-%m-%d_%H-%M-%S")
    output_file = f"relatorio_estrutura_bd_{data_hora_nome}.md"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Relatório de Estrutura do Banco de Dados\n\n")
        f.write("## Estrutura das Tabelas\n\n")
        f.write(df.to_markdown(index=False))
        f.write("\n\n## Análise e Recomendações\n\n")
        f.write(feedback)
    print(f"📝 Relatório Markdown gerado: {output_file}")


# --- FUNÇÃO PARA GERAR REQUIREMENTS ---
def generate_requirements(output_file="requirements.txt"):
    requirements = [
        "psycopg2-binary",
        "pandas",
        "transformers",
        "torch",
        "reportlab",
        "tabulate",
        "python-dotenv"
    ]
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(requirements))
    print(f"📦 requirements.txt gerado: {output_file}")
