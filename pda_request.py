import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

class PaodeAcucarScraper:
    def __init__(self):
        self.origin = 'https://www.paodeacucar.com'
        self.products = []
        self.api_key ='paodeacucar'
        self.keyword = ''
        self.page = 1
        self.results_per_page = 12
        self.http = self._configure_session()
        #self.url = f'https://api.linximpulse.com/engage/search/v3/search?apikey={api_key}&origin={self.origin}&page={self.page}&resultsPerPage={self.results_per_page}&terms={keyword}&allowRedirect=true&salesChannel=461&salesChannel-catalogmkp&sortBy=relevance&'
        #self.url = f'https://api.vendas.gpa.digital/{self.name}/search/autocomplete?prefix={keyword}&department=ecom&storeId=461&customerPlus=true&maxTerms=2&maxProducts=3'
#url = 'https://api.vendas.gpa.digital/pa/search/autocomplete?prefix=arroz&department=ecom&storeId=461&customerPlus=true&maxTerms=2&maxProducts=3' #'https://www.paodeacucar.com/busca?terms=arroz'
    def start(self, keyword):
        self.keyword = keyword
        content =  self.search_products()
        return  self.get_product_data(content)


    def _configure_session(self):
        retry_strategy = Retry(
            total=3,
            status_forcelist=[403,429,500, 502,503,504]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session= requests.Session()
        session.mount("https://", adapter)
        session.mount("http://", adapter)
        return session
    
    def search_products(self):
        url = f'https://api.linximpulse.com/engage/search/v3/search?apikey={self.api_key}&origin={self.origin}&page={self.page}&resultsPerPage={self.results_per_page}&terms={keyword}&allowRedirect=true&salesChannel=461&salesChannel-catalogmkp&sortBy=relevance&'


        headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"

        }

        try:
            content = self.http.get(url, headers =headers)
            if content.status_code == 200:
                return content.json()
            else:
                raise(content.status_code)
        except:
            raise(content.status_code)
    def get_product_data(self,content  ):
        if content:
            product = content["products"]
            return product
        else:
            return []

#print(content.json())

        #self.url = f'https://api.linximpulse.com/engage/search/v3/search?apikey={api_key}&origin={self.origin}&page={self.page}&resultsPerPage={self.results_per_page}&terms={keyword}&allowRedirect=true&salesChannel=461&salesChannel-catalogmkp&sortBy=relevance&'



keyword = 'Arroz'
scraper =PaodeAcucarScraper()
data = scraper.start(keyword)
print(data)