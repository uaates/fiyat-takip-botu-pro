import requests
from bs4 import BeautifulSoup

def get_price(product_name, site):
    headers = {"User-Agent": "Mozilla/5.0"}

    if site == "Trendyol":
        url = f"https://www.trendyol.com/sr?q={product_name.replace(' ', '%20')}"
        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")
        try:
            link = "https://www.trendyol.com" + soup.find("div", {"class": "p-card-chldrn-cntnr"}).find("a")["href"]
            price_text = soup.find("span", {"class": "prc-dsc"}).get_text().replace(" TL", "").replace(",", ".")
            return float(price_text), link
        except:
            return None, None

    elif site == "Hepsiburada":
        url = f"https://www.hepsiburada.com/ara?q={product_name.replace(' ', '%20')}"
        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")
        try:
            link = "https://www.hepsiburada.com" + soup.find("li", {"class": "productListContent-item"}).find("a")["href"]
            price_text = soup.find("div", {"data-bind": "markupText:'currentPriceBeforePoint'"}).get_text().replace(".", "").replace(",", ".")
            return float(price_text), link
        except:
            return None, None

    elif site == "Amazon":
        url = f"https://www.amazon.com.tr/s?k={product_name.replace(' ', '+')}"
        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")
        try:
            link = "https://www.amazon.com.tr" + soup.find("div", {"data-component-type": "s-search-result"}).find("a")["href"]
            price_text = soup.find("span", {"class": "a-price-whole"}).get_text().replace(".", "").replace(",", ".")
            return float(price_text), link
        except:
            return None, None

    return None, None
