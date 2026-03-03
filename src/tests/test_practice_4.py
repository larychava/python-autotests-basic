import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains




def test_search_issues(browser):
    browser.get("https://github.com/microsoft/vscode/issues")

    search_field = browser.find_element(By.CSS_SELECTOR, "input[placeholder='Search Issues']")
    search_field.clear()
    search_field.send_keys("in:title bug")
    search_field.send_keys(Keys.ENTER)


def test_author_filter(browser):
    browser.get("https://github.com/microsoft/vscode/issues")

    author_button = browser.find_element(By.XPATH, "//button[.//span[text()='Author']]")
    author_button.click()

    input_field = browser.find_element(By.CSS_SELECTOR, "input[placeholder='Filter authors']")
    input_field.send_keys("bpasero")

    option = browser.find_element(By.XPATH, "//span[text()='bpasero' or text()='author:bpasero']")
    option.click()


def test_advanced_search(browser):

    browser.get("https://github.com/search/advanced")

    language_select = browser.find_element(By.ID, "search_language")
    Select(language_select).select_by_visible_text("Python")
    time.sleep(1)

    stars_search = browser.find_element(By.ID, "search_stars")
    stars_search.send_keys(">20000")

    input_filename = browser.find_element(By.ID, "search_filename")
    input_filename.send_keys("environment.yml")
    time.sleep(1)

    search_button = browser.find_element(By.XPATH, "//button[@type='submit']")
    browser.execute_script("arguments[0].click();", search_button)


def test_skillbox(browser):
    browser.get("https://skillbox.ru/code/")
    browser.find_element(By.XPATH, "//button[contains(., 'Профессия')]").click()

    browser.find_element(By.XPATH, "//span[contains(., 'Длительность')]").click()
    option = browser.find_element(By.XPATH, "//li[contains(., 'От 6 до 12 мес.')]")
    actions = ActionChains(browser)
    actions.move_to_element(option).click().perform()

    browser.find_element(By.XPATH, "//span[contains(., 'Тематика')]").click()
    browser.find_element(By.XPATH, "//li[text()='Python']").click()
    browser.find_element(By.XPATH, "//button[contains(., 'Применить')]").click()

def test_github_commit_activity(browser):
    browser.get("https://github.com/microsoft/vscode/graphs/commit-activity")
    time.sleep(5)
    bar = browser.find_element(By.CSS_SELECTOR,'path[aria-label="Sunday, 23 Mar 2025, 327. Commits."]')
    actions = ActionChains(browser)
    actions.move_to_element(bar).perform()
    tooltip = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "g.svg-tip"))
    )
    tooltip_text = tooltip.text.strip()
    assert "Week of 23 Mar, 2025" in tooltip_text, f"Нет даты в тултипе: {tooltip_text}"
    assert "327" in tooltip_text, f"Нет количества коммитов в тултипе: {tooltip_text}"


























