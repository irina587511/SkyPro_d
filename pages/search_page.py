"""Kinopoisk search page."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class SearchPage(BasePage):
    """Search functionality page object."""

    # Locators
    SEARCH_FIELD = (By.CSS_SELECTOR, "input[data-testid='search-input']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[data-testid='search-button']")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "[data-testid='search-results']")
    FIRST_RESULT = (By.CSS_SELECTOR, "[data-testid='search-result-item']:first-child")
    NO_RESULTS = (By.CSS_SELECTOR, "[data-testid='no-results']")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step("Search movie: {query}")
    def search_movie(self, query: str) -> 'SearchPage':
        """Perform search by movie name or actor."""
        self.input_text(self.SEARCH_FIELD, query)
        self.click_element(self.SEARCH_BUTTON)
        return self

    @allure.step("Check search results present")
    def has_search_results(self) -> bool:
        """Check if search results are displayed."""
        return bool(self.find_element(self.SEARCH_RESULTS))

    @allure.step("Check no results message")
    def has_no_results(self) -> bool:
        """Check if no results message is displayed."""
        try:
            self.find_element(self.NO_RESULTS)
            return True
        except:
            return False

    @allure.step("Click first search result")
    def click_first_result(self) -> 'SearchPage':
        """Click on first search result."""
        self.click_element(self.FIRST_RESULT)
        return self
