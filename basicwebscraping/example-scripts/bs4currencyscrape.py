from bs4 import BeautifulSoup
import urllib3
from urllib3.exceptions import NotOpenSSLWarning
import requests

urllib3.disable_warnings(NotOpenSSLWarning)

"""
This script does currency conversion through webscraping using beautiful soup
To execute the
"""



def get_currency(in_currency, out_currency, amount):
    url = f'https://www.x-rates.com/calculator/?from={in_currency}&to={out_currency}&amount={amount}'
    content = requests.get(url).text
    soup = BeautifulSoup(content, 'html.parser')
    rate = soup.find("span", class_="ccOutputRslt").getText()
    return rate


current_rate = get_currency('PLN', 'USD', 450)
print(current_rate)