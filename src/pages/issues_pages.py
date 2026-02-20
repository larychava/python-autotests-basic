from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class IssuesPage:
    URL = "https://github.com/microsoft/vscode/issues"

    SEARCH_FIELD = (By.CSS_SELECTOR, "input[placeholder='Search Issues']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def search_in_title_with_keyword(self, keyword: str):
        field = self.driver.find_element(*self.SEARCH_FIELD)
        field.send_keys(f"in:title {keyword}")
        field.send_keys(Keys.ENTER)