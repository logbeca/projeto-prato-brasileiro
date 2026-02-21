from playwright.sync_api import sync_playwright
import pandas as pd
import time

KEYWORD = "arroz"
URL = f"https://mercado.carrefour.com.br/busca/{KEYWORD}"

data = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print("Abrindo busca Carrefour...")
    page.goto(URL, wait_until="domcontentloaded")
    page.wait_for_timeout(7000)

    print("Scroll para carregar produtos...")
    for _ in range(5):
        page.mouse.wheel(0, 5000)
        page.wait_for_timeout(1500)

    # 👉 seleciona todos os cards de produto
    products = page.locator("a[data-testid='search-product-card']")
    count = products.count()
    print(f"{count} produtos encontrados")

    links = []

    for i in range(min(count, 10)):
        product = products.nth(i)

        # título dentro do card
        title_locator = product.locator("h2")
        title = title_locator.inner_text().strip() if title_locator.count() > 0 else ""

        link = product.get_attribute("href")
        if not title or not link:
            continue

        if link.startswith("/"):
            link = "https://mercado.carrefour.com.br" + link

        links.append((title, link))

    # ======================
    # Abrir cada produto e pegar preço
    # ======================
    for title, link in links:
        try:
            print("Abrindo produto:", title)
            product_page = browser.new_page()
            product_page.goto(link, wait_until="domcontentloaded")
            product_page.wait_for_timeout(3000)

            # seletor do preço
            price_locator = product_page.locator("span.text-price-default")
            price = (
                price_locator.first.inner_text().strip()
                if price_locator.count() > 0
                else "Preço não encontrado"
            )

            product_page.close()
            data.append({
                "Title": title,
                "Price": price,
                "Link": link
            })

            print("OK:", title, "|", price)
            time.sleep(1)

        except Exception as e:
            print("Erro:", e)

    browser.close()

df = pd.DataFrame(data)
print("\nResultado final:\n")
print(df)

df.to_csv("produtos_carrefour.csv", index=False)
print("\nCSV salvo!")
