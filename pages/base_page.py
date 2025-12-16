"""Base page class for Page Object Model."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Optional, Any
import allure


class BasePage:
    """Base class for all page objects."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, 10)

    @allure.step("Open page: {url}")
    def open(self, url: str) -> None:
        """Open page with given URL."""
        self.driver.get(url)

    @allure.step("Find element: {locator}")
    def find_element(self, locator: tuple[str, str]) -> Optional[Any]:
        """Find element with explicit wait."""
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Click element: {locator}")
    def click_element(self, locator: tuple[str, str]) -> None:
        """Click element with explicit wait."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Input text '{text}' into: {locator}")
    def input_text(self, locator: tuple[str, str], text: str) -> None:
        """Input text into element."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)
