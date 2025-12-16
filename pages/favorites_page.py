"""Kinopoisk favorites page."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class FavoritesPage(BasePage):
    """Favorites functionality page object."""

    # Locators
    FAVORITE_BUTTON = (By.CSS_SELECTOR, "[data-testid='favorite-button']")
    FAVORITE_ACTIVE = (By.CSS_SELECTOR, "[data-testid='favorite-button'][aria-pressed='true']")
    MOVIE_PAGE_FAVORITE = (By.CSS_SELECTOR, "button[title*='Любимые']")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step("Add movie to favorites")
    def add_to_favorites(self) -> 'FavoritesPage':
        """Click add to favorites button."""
        self.click_element(self.MOVIE_PAGE_FAVORITE)
        return self

    @allure.step("Remove movie from favorites")
    def remove_from_favorites(self) -> 'FavoritesPage':
        """Click remove from favorites button."""
        self.click_element(self.MOVIE_PAGE_FAVORITE)
        return self

    @allure.step("Check favorite button active")
    def is_favorite_active(self) -> bool:
        """Check if favorite button is active."""
        try:
            self.find_element(self.FAVORITE_ACTIVE)
            return True
        except:
            return False
