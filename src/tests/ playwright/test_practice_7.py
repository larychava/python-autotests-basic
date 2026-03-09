import pytest
from playwright.sync_api import Page, expect
pytestmark = pytest.mark.playwright


def  test_github_issues_title_filter(page: Page):
    page.goto("https://github.com/microsoft/vscode/issues")
    search_input = page.locator("input[placeholder='Search Issues']")
    search_input.fill("in:title bug")
    search_input.press("Enter")

    titles = page.locator('li[role="listitem"] div[aria-label]').all_text_contents()
    for title in titles:
        assert "bug" in title.lower(), f"В названии нет 'bug': {title}"


def test_github_issues_author_filter(page):
    page.goto("https://github.com/microsoft/vscode/issues")
    page.locator('[data-testid="authors-anchor-button"]').click()
    page.locator('input[aria-label="Filter authors"]').fill("bpasero")
    page.get_by_text("bpasero", exact=True).click()
    authors = page.locator('a[data-hovercard-type="user"]')
    expect(authors).to_contain_text(["bpasero"])


def test_advanced_search_python_stars_filename(page):
    page.goto("https://github.com/search/advanced")
    page.get_by_label("Written in this language").select_option("Python")
    stars_input = page.locator('#search_stars')
    stars_input.fill(">20000")
    page.locator('#search_filename').fill("environment.yml")
    page.locator("#adv_code_search button[type=submit]").click()

    stars = page.locator('a[href$="/stargazers"]')
    texts = stars.all_text_contents()

    for t in texts:
        value = float(t.lower().replace("k", ""))
        assert value > 20

def test_skillbox_filters_profession_duration_and_topic(page):
    page.goto(
        "https://skillbox.ru/code/",
        wait_until="domcontentloaded",
        timeout=60000
    )

    page.wait_for_selector(".programs-filter-desktop", timeout=30000)

    tab = page.locator("button.programs-filter-desktop__tab", has_text="Профессия")
    tab.wait_for(state="attached", timeout=20000)
    tab.scroll_into_view_if_needed()
    tab.click()
    page.get_by_text("Длительность", exact=True).click()
    page.get_by_text("От 6 до 12 мес.", exact=True).click()
    page.get_by_text("Тематика", exact=True).click()
    page.locator("li.ui-round-select__item", has_text="Python").click()
    page.wait_for_timeout(500)
    apply_btn = page.locator(".ui-button", has_text="Применить")
    apply_btn.wait_for(state="visible", timeout=5000)
    apply_btn.scroll_into_view_if_needed()
    apply_btn.click()

    page.wait_for_timeout(1000)
    page.mouse.wheel(0, 2000)
    page.wait_for_timeout(1000)

    cards = page.locator(".product-card-new__wrapper")
    count = cards.count()
    assert count > 0

    import re

    for i in range(count):
        card = cards.nth(i)
        expect(card.get_by_text("Профессия")).to_be_visible()
        duration_text = card.locator(".product-card-new__feature").first.text_content().strip()
        months = int(re.search(r"\d+", duration_text).group())
        assert 6 <= months <= 12


def test_commit_activity_tooltip_values(page):
  page.goto("https://github.com/microsoft/vscode/graphs/commit-activity")
  point = page.locator("path.highcharts-point").nth(3)
  point.hover()
  label = point.get_attribute("aria-label")
  assert "Commits" in label
  assert "," in label










