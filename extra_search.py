from playwright.sync_api import sync_playwright
import pandas as pd
import time

KEYWORD = "arroz"
URL = f"https://www.extramercado.com.br/busca?terms={KEYWORD}"

data = []

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print("Abrindo busca...")
    page.goto(URL, timeout=60000)

    print("Esperando produtos...")
    page.wait_for_timeout(7000)

    print("Scroll...")
    for _ in range(5):
        page.mouse.wheel(0, 5000)
        page.wait_for_timeout(1500)

    products = page.locator("a[href*='/produto/']")
    count = products.count()

    print(f"{count} produtos encontrados")

    for i in range(min(count, 10)):

        try:
            product = products.nth(i)

            link = product.get_attribute("href")

            if not link:
                continue

            if link.startswith("/"):
                link = "https://www.extramercado.com.br" + link

            title = product.inner_text().split("\n")[0].strip()

            if not title:
                continue

            print("Abrindo produto:", title)

            product_page = browser.new_page()
            product_page.goto(link, timeout=60000)

            product_page.wait_for_selector("text=R$", timeout=10000)

            price_locator = product_page.locator("text=R$")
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

df.to_csv("produtos_extra.csv", index=False)
print("\nCSV salvo!")
