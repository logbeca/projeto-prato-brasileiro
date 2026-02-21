from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time

keyword = "arroz"
url = f"https://lista.mercadolivre.com.br/{keyword}"

data = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # True se não quiser abrir navegador
    page = browser.new_page()

    # Carrega página
    page.goto(url, wait_until="domcontentloaded", timeout=60000)

    # Pequena espera para garantir carregamento
    time.sleep(5)

    # Pega HTML renderizado
    html = page.content()

    soup = BeautifulSoup(html, "html.parser")

    # Cada card de produto
    products = soup.select("div.poly-card")

    for product in products:

        title_tag = product.select_one("h3.poly-component__title-wrapper")
        link_tag = product.select_one("a.poly-component__title")

        fraction = product.select_one("span.andes-money-amount__fraction")
        cents = product.select_one("span.andes-money-amount__cents")

        # Monta preço completo
        if fraction:
            price = fraction.text.strip()
            if cents:
                price += "," + cents.text.strip()
        else:
            price = None

        data.append({
            "Title": title_tag.text.strip() if title_tag else None,
            "Price": price,
            "Link": link_tag["href"] if link_tag else None
        })

    browser.close()

# Transformar em DataFrame
df = pd.DataFrame(data)

# Salvar CSV
df.to_csv("mercado_livre_arroz.csv", index=False, encoding="utf-8-sig")

print("Scraping finalizado com sucesso!")
print(df.head())
