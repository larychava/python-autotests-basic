from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_skillbox_title():
    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)
    driver.get("https://skillbox.ru")

    assert "Skillbox" in driver.title

    driver.quit()