
# Descrição: Automação local simulando um robô de digitação e salvamento de arquivo

import pyautogui
import time
import os

# Adiciona um tempo pra cancelar caso algo saia do controle (move o mouse pro canto superior)
pyautogui.FAILSAFE = True

# Cria pasta de resultados
os.makedirs("resultados", exist_ok=True)

print("Iniciando automação local...")

# Abre o editor de texto (no meu caso estou usando Gedit)
os.system("gedit &")
time.sleep(3)  # espera o programa abrir

# Digita o texto automaticamente
texto = """Automação Local
Autor: Vinícius Sena

Este texto foi digitado automaticamente por um script Python,
simulando o comportamento de um robô RPA.
"""

pyautogui.typewrite(texto, interval=0.05)
time.sleep(1)

# Abre o menu de salvar (Ctrl+S)
pyautogui.hotkey("ctrl", "s")
time.sleep(2)

# Digita o caminho e nome do arquivo
pyautogui.typewrite("/home/vinicius-sena/Documentos/Projetos/portifolio_rpa/3_automation_local/resultados/texto_automatizado.txt")
time.sleep(1)

# Pressiona Enter pra confirmar
pyautogui.press("enter")
time.sleep(2)

# Fecha o editor (Ctrl+Q)
pyautogui.hotkey("ctrl", "q")

print("Automação concluída! Arquivo salvo em resultados/texto_automatizado.txt")
