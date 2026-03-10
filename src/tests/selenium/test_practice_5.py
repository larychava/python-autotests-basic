import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
import time
from helpers.ui_actions import (
    open_url,
    find,
    find_all,
    click,
    type_text,
    js_click
)


@allure.suite("GitHub — тесты поиска и фильтрации")
@allure.title("Поиск задач по слову 'bug' в заголовке")
def test_search_issues(browser):
    open_url(browser, "https://github.com/microsoft/vscode/issues")

    search_field = find(browser, (By.CSS_SELECTOR, "input[placeholder='Search Issues']"))
    search_field.clear()
    search_field.send_keys("in:title bug")
    search_field.send_keys(Keys.ENTER)

    issues = find_all(browser, (By.CSS_SELECTOR, "div[class*='ListView'] li[role='listitem']"))
    assert len(issues) > 0

    for issue in issues:
        try:
            title_el = issue.find_element(By.CSS_SELECTOR, "a.Link--primary")
        except Exception:
            continue

        title = title_el.text.lower()
        assert "bug" in title, f"В названии задачи нет слова 'bug': {title}"


@allure.suite("GitHub — тесты поиска и фильтрации")
@allure.title("Фильтрация задач по автору bpasero")
def test_author_filter(browser):
    open_url(browser, "https://github.com/microsoft/vscode/issues")

    click(browser, (By.XPATH, "//button[.//span[text()='Author']]"))
    type_text(browser, (By.CSS_SELECTOR, "input[placeholder='Filter authors']"), "bpasero")
    click(browser, (By.XPATH, "//span[text()='bpasero' or text()='author:bpasero']"))

    WebDriverWait(browser, 10).until(
        EC.url_contains("author%3Abpasero")
    )

    issues = find_all(
        browser,
        (By.CSS_SELECTOR, "div[class*='ListView'] li[role='listitem']")
    )

    for issue in issues:
        aria = issue.get_attribute("aria-label").lower()
        if "opened by" not in aria:
            continue
        assert "opened by bpasero" in aria, f"Неверный автор: {aria}"


@allure.suite("GitHub — тесты поиска и фильтрации")
@allure.title("Расширенный поиск репозиториев по языку и звёздам")
def test_advanced_search(browser):
    open_url(browser, "https://github.com/search/advanced")

    find(browser, (By.ID, "search_language"), timeout=40)

    Select(find(browser, (By.ID, "search_language"))).select_by_visible_text("Python")
    type_text(browser, (By.ID, "search_stars"), ">20000")

    js_click(browser, (By.XPATH, "//button[@type='submit']"))

    repo_links = find_all(browser, (By.CSS_SELECTOR, "a.v-align-middle"), timeout=40)
    assert len(repo_links) > 0

    valid_repo_found = False

    for item in browser.find_elements(By.CSS_SELECTOR, "div.search-title + div div"):
        try:
            stars_el = item.find_element(By.CSS_SELECTOR, "a[href$='stargazers'] span")
        except Exception:
            continue

        stars_text = stars_el.text.strip().lower()

        if stars_text.endswith("k"):
            number = float(stars_text[:-1]) * 1000
        else:
            number = int(stars_text.replace(",", ""))

        if number > 20000:
            valid_repo_found = True
            break

    assert valid_repo_found


@allure.suite("Skillbox — фильтрация образовательных программ")
@allure.title("Фильтрация программ по профессии, длительности и тематике")
def test_skillbox(browser):
    open_url(browser, "https://skillbox.ru/code/")

    click(browser, (By.XPATH, "//button[contains(., 'Профессия')]"))

    click(browser, (By.XPATH, "//span[contains(., 'Длительность')]"))
    option = find(browser, (By.XPATH, "//li[contains(text(), 'От 6 до 12 мес.')]"))
    ActionChains(browser).move_to_element(option).click().perform()

    click(browser, (By.XPATH, "//span[contains(., 'Тематика')]"))
    click(browser, (By.XPATH, "//li[text()='Python']"))
    click(browser, (By.XPATH, "//button[contains(., 'Применить')]"))

    gallery = find(browser, (By.CSS_SELECTOR, "div.programs-gallery"))
    cards = gallery.find_elements(By.CSS_SELECTOR, "article")

    assert cards, "После применения фильтров не найдено ни одной карточки"

    for card in cards:
        direction = card.find_element(
            By.CSS_SELECTOR,
            "span.product-card-new__direction"
        ).text.strip().lower()

        assert "профессия" in direction, \
            f"Карточка не относится к типу 'Профессия':\n{card.text}"

        duration_elements = card.find_elements(
            By.CSS_SELECTOR,
            "li.product-card-new__feature"
        )

        if duration_elements:
            duration_text = duration_elements[0].text.strip().lower()
            months = int(duration_text.split()[0])

            assert 6 <= months <= 12, \
                f"Длительность {months} мес. вне диапазона 6–12:\n{card.text}"


@allure.suite("GitHub — графики активности")
@allure.title("Проверка тултипа на графике активности коммитов")
def test_github_commit_activity(browser):
    open_url(browser, "https://github.com/microsoft/vscode/graphs/commit-activity")

    time.sleep(5)

    bar = find(
        browser,
        (By.CSS_SELECTOR, 'path[aria-label="Sunday, 23 Mar 2025, 327. Commits."]')
    )

    ActionChains(browser).move_to_element(bar).perform()

    tooltip = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.highcharts-tooltip"))
    )

    tooltip_text = tooltip.text.strip()

    assert "Week of 23 Mar, 2025" in tooltip_text, f"Нет даты в тултипе: {tooltip_text}"
    assert "327" in tooltip_text, f"Нет количества коммитов в тултипе: {tooltip_text}"
