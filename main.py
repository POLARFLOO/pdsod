import time 
import hashlib
import requests
from playwright.sync_api import sync_playwright

TOKEN = "8610583976:AAEzAu09gTdUOxNSKL0fELpnHtvy8ak2_ZA"
CHAT_ID = "7989009514"
URL = "https://siiaa.cbachilleres.edu.mx/apps/SiiAA/portabilidad/"

def enviar(texto):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": texto}
    )

def get_page_text():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(URL, timeout=60000)
        time.sleep(5)  # espera JS

        content = page.content()
        browser.close()

        return content

def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()

print("🚀 Monitor iniciado (modo PRO anti-403)")

old_hash = None

while True:
    try:
        html = get_page_text()
        new_hash = hash_text(html)

        if old_hash is None:
            old_hash = new_hash
            enviar("🟢 Monitor activo PRO")
        elif new_hash != old_hash:
            enviar("🚨 CAMBIO DETECTADO EN LA PÁGINA")
            old_hash = new_hash
        else:
            print("Sin cambios")

    except Exception as e:
        print("Error:", e)
        enviar(f"⚠️ Error monitor: {e}")

    time.sleep(60)