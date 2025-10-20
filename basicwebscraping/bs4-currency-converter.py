from bs4 import BeautifulSoup
import urllib3
from urllib3.exceptions import NotOpenSSLWarning
import requests


urllib3.disable_warnings(NotOpenSSLWarning)
# def get_currency(in_currency, out_currency, amount):
#     url = f'https://www.x-rates.com/calculator/?from={in_currency}&to={out_currency}&amount={amount}'
#     content = requests.get(url).text
#     soup = BeautifulSoup(content, 'html.parser')
#     rate = soup.find("span", class_="ccOutputRslt").getText()
#     return rate
#
# current_rate = get_currency('PLN', 'AUD', 450)
# print(current_rate)


#### More advanced
base_currency = input("Enter your base currency code (e.g., USD): ")
conversion_currency = input("Enter the currency code to convert to (e.g., EUR): ")
amount = input("Enter the amount you want to convert: ")

def get_currency(in_currency, out_currency, amount):
    url = f'https://www.x-rates.com/calculator/?from={in_currency}&to={out_currency}&amount={amount}'
    content = requests.get(url).text
    soup = BeautifulSoup(content, 'html.parser')
    rate = soup.find("span", class_="ccOutputRslt").getText()
    return rate

# current_rate = get_currency('PLN', 'AUD', 450)
current_rate = get_currency(base_currency, conversion_currency, amount)

print(current_rate)