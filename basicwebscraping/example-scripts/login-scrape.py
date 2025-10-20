from selenium import webdriver
from selenium.webdriver.ie.service import Service
from selenium.webdriver.common.keys import Keys
import time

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
    driver.get("https://automated.pythonanywhere.com/login/")
    return driver

def clean_text(text):
    """Extract only the temperature from text"""
    output= float(text.split(": ")[1])
    return output


def main():
    driver = get_driver()
    driver.find_element(by="id", value="id_username").send_keys("automated")
    time.sleep(2)
    driver.find_element(by="id", value="id_password").send_keys("automatedautomated" + Keys.RETURN)
    time.sleep(2)
    # print(driver.current_url)
    driver.find_element(by="xpath", value="/html/body/nav/div/a").click()
    time.sleep(2)

    # scrape temperature
    text = driver.find_element(by="xpath", value="/html/body/div[1]/h1[2]").text
    with open("file.txt", "w") as file:
        file.write(str(clean_text(text)))
    return clean_text(text)



print(main())



