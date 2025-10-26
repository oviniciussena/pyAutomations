
# Descrição: Coleta as manchetes principais do portal G1 e salva em CSV.

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import csv

# === CONFIGURAÇÕES ===
URL = "https://g1.globo.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ViniBot/1.0)"}
LOG_FILE = "log_scraper.txt"
CSV_FILE = "noticias.csv"

def log(msg):
    """Grava mensagens no arquivo de log."""

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {msg}\n")

def salvar_csv(dados):
    """Salva as notícias em formato CSV."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Título", "Link"])
        writer.writerows(dados)

def coletar_noticias():
    """Faz o scraping das manchetes principais do G1."""
    try:
        log("Iniciando coleta de notícias...")
        resposta = requests.get(URL, headers=HEADERS)
        resposta.raise_for_status()

        sopa = BeautifulSoup(resposta.text, "html.parser")
        manchetes = sopa.select("a.feed-post-link")

        noticias = []
        for item in manchetes[:10]:  # Pega apenas as 10 principais
            titulo = item.get_text(strip=True)
            link = item.get("href")
            noticias.append([titulo, link])

        salvar_csv(noticias)
        log(f"Foram coletadas {len(noticias)} notícias com sucesso.")
        print(f"✅ {len(noticias)} notícias salvas em '{CSV_FILE}'.")
    
    except Exception as e:
        log(f"Erro: {e}")
        print(f"Erro durante a execução: {e}")

# === EXECUÇÃO PRINCIPAL ===
if __name__ == "__main__":
    coletar_noticias()
