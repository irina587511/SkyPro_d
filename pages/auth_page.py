"""Kinopoisk authorization page."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class AuthPage(BasePage):
    """Authorization page object."""

    # Locators
    LOGIN_FIELD = (By.NAME, "login")
    PASSWORD_FIELD = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    QR_BUTTON = (By.XPATH, "//button[contains(text(), 'QR-код')]")
    USER_MENU = (By.CSS_SELECTOR, "[data-testid='user-menu']")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step("Login with email: {login}")
    def login_with_email(self, login: str, password: str) -> 'AuthPage':
        """Login using email and password."""
        self.input_text(self.LOGIN_FIELD, login)
        self.input_text(self.PASSWORD_FIELD, password)
        self.click_element(self.SUBMIT_BUTTON)
        return self

    @allure.step("Click QR login button")
    def click_qr_login(self) -> 'AuthPage':
        """Click QR-code login button."""
        self.click_element(self.QR_BUTTON)
        return self

    @allure.step("Check if user is authorized")
    def is_user_authorized(self) -> bool:
        """Check if user menu is visible (authorized)."""
        try:
            self.find_element(self.USER_MENU)
            return True
        except:
            return False
