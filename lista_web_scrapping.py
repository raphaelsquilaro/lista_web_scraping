from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import requests
import time

# ==========================================
# CONFIGURAÇÕES DO TELEGRAM
# ==========================================

TOKEN = "SEU_TOKEN"
CHAT_ID = "SEU_CHAT_ID"

# ==========================================
# ABRIR NAVEGADOR
# ==========================================

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

url = "https://www.amazon.com.br/Data-Science-Do-Zero-Fundamentais/dp/8550811769"

driver.get(url)

# Aguarda carregamento da página
time.sleep(5)

# ==========================================
# CAPTURAR PREÇO
# ==========================================

inteiro = driver.find_element(By.CLASS_NAME, "a-price-whole").text
decimal = driver.find_element(By.CLASS_NAME, "a-price-fraction").text

# Remove pontos de milhar
inteiro = inteiro.replace(".", "").replace(",", "")

# Monta valor final
preco = float(f"{inteiro}.{decimal}")

print(f"Preço encontrado: R$ {preco:.2f}")

# ==========================================
# VERIFICAR PREÇO
# ==========================================

if preco < 100:
    
    mensagem = f"🔥 Compre agora!\n\nPreço encontrado: R$ {preco:.2f}\n{url}"

    telegram_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    dados = {
        "chat_id": CHAT_ID,
        "text": mensagem
    }

    resposta = requests.post(telegram_url, data=dados)

    if resposta.status_code == 200:
        print("Mensagem enviada para o Telegram!")
    else:
        print("Erro ao enviar mensagem.")

else:
    print("Preço acima de R$ 100. Nenhuma mensagem enviada.")

# ==========================================
# FECHAR NAVEGADOR
# ==========================================

driver.quit()