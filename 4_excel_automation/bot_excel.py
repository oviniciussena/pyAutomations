import pandas as pd
import os
import smtplib
from email.message import EmailMessage

# === CONFIGURAÇÕES ===
INPUT_PATH = "dados/funcionarios.xlsx"
OUTPUT_PATH = "resultados/relatorio.xlsx"
EMAIL_REMETENTE = "remetente@gmail.com"         # <- coloque aqui o seu e-mail
EMAIL_SENHA = "senha_de_app"                   # <- senha de app (não a senha da conta)
EMAIL_DESTINATARIO = "destinatario@gmail.com" # <- para quem o relatório será enviado

print("Iniciando automação de planilhas...")

# === 1. Verifica se o arquivo existe ===
if not os.path.exists(INPUT_PATH):
    print(f"Arquivo não encontrado: {INPUT_PATH}")
    exit()

# === 2. Lê a planilha ===
df = pd.read_excel(INPUT_PATH, engine="openpyxl")
print("Planilha carregada com sucesso!\n")

# === 3. Calcula salário líquido e status ===
df["Salário Líquido"] = df["Salário"] * 0.9
df["Status"] = df["Salário Líquido"].apply(lambda s: "Ok" if s >= 3000 else "Abaixo da média")

# === 4. Cria pasta resultados ===
os.makedirs("resultados", exist_ok=True)

# === 5. Salva o relatório ===
df.to_excel(OUTPUT_PATH, index=False)
print(f"Relatório salvo em: {OUTPUT_PATH}\n")

# === 6. Envia por e-mail ===
def enviar_email():
    print("Enviando relatório por e-mail...")

    msg = EmailMessage()
    msg["Subject"] = "Relatório de Funcionários - Automação Python"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_DESTINATARIO
    msg.set_content("Segue em anexo o relatório atualizado dos funcionários.\n\nAutomação by Vinicius Sena")

    # Anexa o arquivo Excel
    with open(OUTPUT_PATH, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="relatorio.xlsx")

    # Conexão segura com o servidor SMTP (Gmail)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_REMETENTE, EMAIL_SENHA)
        smtp.send_message(msg)

    print("E-mail enviado com sucesso!")

# === 7. Executa o envio ===
try:
    enviar_email()
except Exception as e:
    print(f"Falha ao enviar e-mail: {e}")

print("\n Automação concluída com sucesso!")
