import pytest
import undetected_chromedriver as uc
from config.settings import logger

pytestmark = pytest.mark.selenium


@pytest.fixture(scope="session")
def driver():
    logger.info("Запускаем браузер Chrome через undetected_chromedriver")

    options = uc.ChromeOptions()
    options.add_argument(r'--user-data-dir=C:\Users\Liliya\AppData\Local\Google\Chrome Beta\User Data')
    options.add_argument('--profile-directory=Default')

    driver = uc.Chrome(
        browser_executable_path=r"C:\Program Files\Google\Chrome Beta\Application\chrome.exe",
        version_main=146,
        options=options
    )
    driver.set_window_size(width=1920, height=1080)

    logger.info("Браузер успешно запущен")

    yield driver

    logger.info("Закрываем браузер Chrome")
    driver.quit()
    logger.info("Браузер закрыт")
