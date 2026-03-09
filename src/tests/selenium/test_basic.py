import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from helpers.ui_actions import open_url


@allure.suite("Skillbox — проверка сайта")
@allure.title("Проверка заголовка главной страницы Skillbox")
def test_skillbox_title():
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)

    open_url(driver, "https://skillbox.ru")

    assert "Skillbox" in driver.title

    driver.quit()
