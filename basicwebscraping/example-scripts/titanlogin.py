from selenium import webdriver
from selenium.webdriver.ie.service import Service
from selenium.webdriver.common.keys import Keys
import time
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
urllib3.disable_warnings(urllib3.exceptions.NotOpenSSLWarning)

service = Service('../chromedriver-mac-arm64/chromedriver')
def get_driver():
    #Setting the options to make browsing easier
    options = webdriver.ChromeOptions()
    options.add_argument("disable-infobars")
    options.add_argument("start-maximized")
    options.add_argument("disable-dev-shm-usage")
    options.add_argument("no-sandbox")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(service=service, options=options )
    driver.get("https://titan22.com/account/login?return_url=%2Faccount")
    return driver

def main():
    driver = get_driver()
    driver.find_element(by="id", value="CustomerEmail").send_keys("admin1@admin.com")
    time.sleep(2)
    driver.find_element(by="id", value="CustomerPassword").send_keys("admin" + Keys.RETURN)
    time.sleep(2)
    driver.find_element(by="xpath", value="/html/body/footer/div/section/div/div[1]/div[1]/div[1]/nav/ul/li[1]/a").click()
    print(driver.current_url)



print(main())



