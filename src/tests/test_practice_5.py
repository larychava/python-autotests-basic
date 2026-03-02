
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
import time

def test_search_issues(browser):
    browser.get("https://github.com/microsoft/vscode/issues")

    search_field = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Search Issues']"))
    )

    search_field.clear()
    search_field.send_keys("in:title bug")
    search_field.send_keys(Keys.ENTER)

    issues = WebDriverWait(browser, 10).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, "div[class*='ListView'] li[role='listitem']")
        )
    )

    assert len(issues) > 0

    for issue in issues:
        try:
            title_el = issue.find_element(By.CSS_SELECTOR, "a.Link--primary")
        except:
            continue

        title = title_el.text.lower()
        assert "bug" in title, f"В названии задачи нет слова 'bug': {title}"


def test_author_filter(browser):
    browser.get("https://github.com/microsoft/vscode/issues")

    browser.find_element(By.XPATH, "//button[.//span[text()='Author']]").click()
    browser.find_element(By.CSS_SELECTOR, "input[placeholder='Filter authors']").send_keys("bpasero")
    browser.find_element(By.XPATH, "//span[text()='bpasero' or text()='author:bpasero']").click()

    WebDriverWait(browser, 10).until(
        EC.url_contains("author%3Abpasero")
    )

    issues = WebDriverWait(browser, 10).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, "div[class*='ListView'] li[role='listitem']")
        )
    )

    for issue in issues:
        aria = issue.get_attribute("aria-label").lower()
        if "opened by" not in aria:
            continue
        assert "opened by bpasero" in aria, f"Неверный автор: {aria}"


import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def test_advanced_search(browser):
    browser.get("https://github.com/search/advanced")

    WebDriverWait(browser, 40).until(
        EC.visibility_of_element_located((By.ID, "search_language"))
    )

    Select(browser.find_element(By.ID, "search_language")).select_by_visible_text("Python")
    browser.find_element(By.ID, "search_stars").send_keys(">20000")

    search_button = browser.find_element(By.XPATH, "//button[@type='submit']")
    browser.execute_script("arguments[0].click();", search_button)

    repo_links = WebDriverWait(browser, 40).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.v-align-middle"))
    )

    assert len(repo_links) > 0

    valid_repo_found = False

    for item in browser.find_elements(By.CSS_SELECTOR, "div.search-title + div div"):
        try:
            stars_el = item.find_element(By.CSS_SELECTOR, "a[href$='stargazers'] span")
        except:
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
def test_skillbox(browser):
    browser.get("https://skillbox.ru/code/")
    browser.find_element(By.XPATH, "//button[contains(., 'Профессия')]").click()

    browser.find_element(By.XPATH, "//span[contains(., 'Длительность')]").click()
    option = browser.find_element(By.XPATH, "//li[contains(text(), 'От 6 до 12 мес.')]")
    actions = ActionChains(browser)
    actions.move_to_element(option).click().perform()

    browser.find_element(By.XPATH, "//span[contains(., 'Тематика')]").click()
    browser.find_element(By.XPATH, "//li[text()='Python']").click()
    browser.find_element(By.XPATH, "//button[contains(., 'Применить')]").click()
    gallery = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div.programs-gallery")
        )
    )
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

def test_github_commit_activity(browser):
    browser.get("https://github.com/microsoft/vscode/graphs/commit-activity")
    time.sleep(5)
    bar = browser.find_element(By.CSS_SELECTOR,'path[aria-label="Sunday, 23 Mar 2025, 327. Commits."]')
    actions = ActionChains(browser)
    actions.move_to_element(bar).perform()
    tooltip = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.highcharts-tooltip"))
    )
    tooltip_text = tooltip.text.strip()
    assert "Week of 23 Mar, 2025" in tooltip_text, f"Нет даты в тултипе: {tooltip_text}"
    assert "327" in tooltip_text, f"Нет количества коммитов в тултипе: {tooltip_text}"








