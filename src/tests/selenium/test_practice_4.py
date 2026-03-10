import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
from helpers.ui_actions import hover, wait_for
from helpers.ui_actions import (
    open_url,
    click,
    type_text
)


@allure.suite("GitHub — поиск Issues")
@allure.title("Поиск Issues по запросу 'in:title bug'")
def test_search_issues(browser):
    open_url(browser, "https://github.com/microsoft/vscode/issues")

    locator = (By.CSS_SELECTOR, "input[placeholder='Search Issues']")
    type_text(browser, locator, "in:title bug")
    browser.find_element(*locator).send_keys(Keys.ENTER)


@allure.suite("GitHub — фильтры Issues")
@allure.title("Фильтрация Issues по автору bpasero")
def test_author_filter(browser):
    with allure.step("Открываем страницу Issues VS Code"):
        browser.get("https://github.com/microsoft/vscode/issues")

    with allure.step("Открываем фильтр Author"):
        author_button = browser.find_element(By.XPATH, "//button[.//span[text()='Author']]")
        author_button.click()

    with allure.step("Вводим имя автора"):
        input_field = browser.find_element(By.CSS_SELECTOR, "input[placeholder='Filter authors']")
        input_field.send_keys("bpasero")

    with allure.step("Выбираем автора из списка"):
        option = browser.find_element(By.XPATH, "//span[text()='bpasero' or text()='author:bpasero']")
        option.click()


@allure.suite("GitHub — расширенный поиск")
@allure.title("Поиск Python‑репозиториев со звёздами >20000 и файлом environment.yml")
def test_advanced_search(browser):
    open_url(browser, "https://github.com/search/advanced")

    language_select = browser.find_element(By.ID, "search_language")
    Select(language_select).select_by_visible_text("Python")

    type_text(browser, (By.ID, "search_stars"), ">20000")
    type_text(browser, (By.ID, "search_filename"), "environment.yml")

    browser.find_element(By.XPATH, "//button[@type='submit']").click()


@allure.suite("Skillbox — фильтры каталога")
@allure.title("Фильтрация курсов по длительности и тематике Python")
def test_skillbox(browser):
    open_url(browser, "https://skillbox.ru/code/")

    click(browser, (By.XPATH, "//button[contains(., 'Профессия')]"))

    click(browser, (By.XPATH, "//span[contains(., 'Длительность')]"))
    option = browser.find_element(By.XPATH, "//li[contains(., 'От 6 до 12 мес.')]")
    ActionChains(browser).move_to_element(option).click().perform()

    click(browser, (By.XPATH, "//span[contains(., 'Тематика')]"))
    click(browser, (By.XPATH, "//li[text()='Python']"))

    click(browser, (By.XPATH, "//button[contains(., 'Применить')]"))


@allure.suite("GitHub — графики активности")
@allure.title("Наведение на столбец графика активности коммитов")
def test_github_commit_activity(browser):
    open_url(browser, "https://github.com/microsoft/vscode/graphs/commit-activity")

    bar_locator = (By.CSS_SELECTOR, 'path[aria-label="Sunday, 23 Mar 2025, 327. Commits."]')
    hover(browser, bar_locator)

    tooltip = wait_for(browser, (By.CSS_SELECTOR, "g.svg-tip"))
    tooltip_text = tooltip.text.strip()

    assert "Week of 23 Mar, 2025" in tooltip_text
    assert "327" in tooltip_text
