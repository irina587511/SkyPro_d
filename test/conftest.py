"""Pytest configuration and fixtures."""

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import config
from pages.auth_page import AuthPage
from pages.search_page import SearchPage
from pages.favorites_page import FavoritesPage


@pytest.fixture(scope="session")
def chrome_driver():
    """Chrome WebDriver fixture."""
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=webdriver.ChromeService(ChromeDriverManager().install()),
        options=options
    )
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def auth_page(chrome_driver):
    """Auth page fixture."""
    return AuthPage(chrome_driver)


@pytest.fixture
def search_page(chrome_driver):
    """Search page fixture."""
    return SearchPage(chrome_driver)


@pytest.fixture
def favorites_page(chrome_driver):
    """Favorites page fixture."""
    return FavoritesPage(chrome_driver)
