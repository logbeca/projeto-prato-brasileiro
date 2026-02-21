from playwright.sync_api import sync_playwright
import pandas as pd

keyword = "arroz"
url = f"https://sondadelivery.com.br/delivery/busca/{keyword}"

data = []

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print("Abrindo página...")
    page.goto(url, timeout=60000)

    page.wait_for_timeout(7000)

    print("Scroll para carregar produtos...")
    for _ in range(4):
        page.mouse.wheel(0, 6000)
        page.wait_for_timeout(2000)

    products = page.locator("a[href*='/produto/']")

    count = products.count()
    print(f"{count} produtos encontrados")

    for i in range(min(count, 20)):

        product = products.nth(i)

        try:
            
            card = product.locator(
                "xpath=ancestor::*[contains(@id,'rptListagemProdutos')]"
            )

            
            raw_text = card.inner_text()
            title = raw_text.split("\n")[0].strip()

            link_locator = card.locator("a.lnk.js-link-produto")

            link = ""
            if link_locator.count() > 0:
                link = link_locator.first.get_attribute("href")

            if link and not link.startswith("http"):
                link = "https://www.sondadelivery.com.br" + link

           
            price_locator = card.locator("span[id*='lblValorPor']")
            price = (
                price_locator.first.inner_text().strip()
                if price_locator.count() > 0
                else "Preço não encontrado"
            )

            if not title:
                continue

            data.append({
                "Title": title,
                "Price": price,
                "Link": link
            })

            print("OK:", title, "|", price)

        except Exception as e:
            print("Erro:", e)

    browser.close()

df = pd.DataFrame(data)

print("\nResultado final:")
print(df)
