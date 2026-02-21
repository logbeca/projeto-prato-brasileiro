import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "pt-BR,pt;q=0.9",
}

session = requests.Session()
session.headers.update(headers)

keyword = "arroz"
url_mercado_livre = f"https://www.atacadao.com.br/{keyword}"

response = session.get(url_mercado_livre)

data = []

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    search_result = soup.find_all("div", class_="ui-search-result")

    for result in search_result:
        link_tag = result.find("a", class_="poly-component__title")
        title_tag = result.find("h3", class_="poly-component__title")
        price_tag = result.find("span", class_="andes-money-amount__fraction")

        title = title_tag.text.strip() if title_tag else None
        price = price_tag.text.strip() if price_tag else None
        link = link_tag.get("href") if link_tag else None

        data.append({
            "Title": title,
            "Price": price,
            "Link": link
        })

# opcional: transformar em DataFrame
df = pd.DataFrame(data)
