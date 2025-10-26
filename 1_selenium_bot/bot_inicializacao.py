
# Descrição: Bot de inicialização automatizado com Selenium + Chrome 141

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from datetime import datetime
import os

# === CONFIGURAÇÕES INICIAIS ===
options = Options()
options.add_argument("--headless")

# --no-sandbox e --disable-dev-shm-usage foi aplicado devido ao meu ambiente Linux.
# essas flags costumam evitar problemas de permissão e erros de memória compartilhada em sistemas com pouco recurso (meu caso no Linux)
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service("/usr/local/bin/chromedriver")

# === INICIALIZAÇÃO DO DRIVER ===
driver = webdriver.Chrome(service=service, options=options)

# === CRIA PASTA PARA SCREENSHOTS ===
os.makedirs("screenshots", exist_ok=True)

# === EXECUÇÃO DO BOT ===
try:
    inicio = datetime.now()
    driver.get("https://www.google.com")

    titulo = driver.title
    url_atual = driver.current_url

    print(f"Robô online.")
    print(f"Página atual: {titulo}")
    print(f"URL: {url_atual}")

    # Captura uma screenshot
    caminho_screenshot = f"screenshots/google.png"
    driver.save_screenshot(caminho_screenshot)

    # Cria log da execução
    with open("log_execucao.txt", "a") as log:
        log.write(f"[{inicio}] Acessou: {url_atual} - Título: {titulo}\n")

except Exception as e:
    print(f"Erro durante execução: {e}")

finally:
    driver.quit()
    print("Bot finalizado com sucesso.")
