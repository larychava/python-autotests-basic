import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import logger
from selenium.webdriver import ActionChains


@allure.step("Открываем URL: {url}")
def open_url(driver, url):
    logger.info(f"Открываем URL: {url}")
    driver.get(url)


@allure.step("Ищем элемент: {locator}")
def find(driver, locator, timeout=10):
    logger.info(f"Ищем элемент: {locator}")
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )


@allure.step("Ищем элементы: {locator}")
def find_all(driver, locator, timeout=10):
    logger.info(f"Ищем элементы: {locator}")
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_all_elements_located(locator)
    )


@allure.step("Кликаем по элементу: {locator}")
def click(driver, locator):
    logger.info(f"Кликаем по элементу: {locator}")
    find(driver, locator).click()


@allure.step("Вводим текст '{text}' в элемент: {locator}")
def type_text(driver, locator, text):
    logger.info(f"Вводим текст '{text}' в элемент: {locator}")
    el = find(driver, locator)
    el.clear()
    el.send_keys(text)


@allure.step("JS‑клик по элементу: {locator}")
def js_click(driver, locator):
    logger.info(f"JS‑клик по элементу: {locator}")
    el = find(driver, locator)
    driver.execute_script("arguments[0].click();", el)


@allure.step("Наводим курсор на элемент: {locator}")
def hover(driver, locator):
    logger.info(f"Наводим курсор на элемент: {locator}")
    el = find(driver, locator)
    ActionChains(driver).move_to_element(el).perform()


@allure.step("Ожидаем появления элемента: {locator}")
def wait_for(driver, locator, timeout=10):
    logger.info(f"Ожидаем появления элемента: {locator}")
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )
