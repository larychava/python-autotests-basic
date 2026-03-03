import pytest
import undetected_chromedriver as uc

@pytest.fixture
def browser():
    options = uc.ChromeOptions()
    options.add_argument(r'--user-data-dir=C:\Users\Liliya\AppData\Local\Google\Chrome Beta\User Data')
    options.add_argument('--profile-directory=Default')

    driver = uc.Chrome(
        browser_executable_path=r"C:\Program Files\Google\Chrome Beta\Application\chrome.exe",
        version_main=146,
        options=options
    )
    driver.set_window_size(1920, 1080)
    return driver