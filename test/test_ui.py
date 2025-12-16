"""UI tests for Kinopoisk.ru."""

import pytest
import allure
from config.settings import config
from pages.auth_page import AuthPage
from pages.search_page import SearchPage
from pages.favorites_page import FavoritesPage


@allure.story("UI Authorization Tests")
@allure.title("Successful login with valid credentials")
@pytest.mark.ui
@pytest.mark.order(1)
def test_ui_successful_login(auth_page: AuthPage):
    """Test successful authorization."""
    with allure.step("Open Kinopoisk main page"):
        auth_page.open(config["ui"].base_url)

    with allure.step("Perform login"):
        auth_page.login_with_email(
            config["test_data"].valid_login,
            config["test_data"].valid_password
        )

    with allure.step("Verify authorization"):
        assert auth_page.is_user_authorized(), "User is not authorized"


@allure.story("UI Search Tests")
@allure.title("Search existing movie")
@pytest.mark.ui
@pytest.mark.order(2)
def test_ui_search_existing_movie(search_page: SearchPage):
    """Test search by existing movie name."""
    with allure.step("Open Kinopoisk main page"):
        search_page.open(config["ui"].base_url)

    with allure.step("Search movie 'king'"):
        search_page.search_movie(config["test_data"].search_movie)

    with allure.step("Verify search results"):
        assert search_page.has_search_results(), "No search results found"


@allure.story("UI Search Tests")
@allure.title("Search by actor name")
@pytest.mark.ui
@pytest.mark.order(3)
def test_ui_search_actor(search_page: SearchPage):
    """Test search by actor name."""
    with allure.step("Open Kinopoisk main page"):
        search_page.open(config["ui"].base_url)

    with allure.step("Search actor 'Keanu Reeves'"):
        search_page.search_movie(config["test_data"].search_actor)

    with allure.step("Verify search results"):
        assert search_page.has_search_results(), "No actor search results"


@allure.story("UI Favorites Tests")
@allure.title("Add movie to favorites (authorized)")
@pytest.mark.ui
@pytest.mark.order(4)
def test_ui_add_to_favorites(auth_page: AuthPage, search_page: SearchPage, favorites_page: FavoritesPage):
    """Test adding movie to favorites by authorized user."""
    # Login first
    auth_page.open(config["ui"].base_url)
    auth_page.login_with_email(
        config["test_data"].valid_login,
        config["test_data"].valid_password
    )

    # Search movie
    search_page.search_movie("king")
    search_page.click_first_result()

    with allure.step("Add to favorites"):
        favorites_page.add_to_favorites()

    with allure.step("Verify favorite status"):
        assert favorites_page.is_favorite_active(), "Movie not added to favorites"


@allure.story("UI Favorites Tests")
@allure.title("Remove movie from favorites")
@pytest.mark.ui
@pytest.mark.order(5)
def test_ui_remove_from_favorites(auth_page: AuthPage, search_page: SearchPage, favorites_page: FavoritesPage):
    """Test removing movie from favorites."""
    # Login and navigate to movie
    auth_page.open(config["ui"].base_url)
    auth_page.login_with_email(
        config["test_data"].valid_login,
        config["test_data"].valid_password
    )
    search_page.search_movie("king")
    search_page.click_first_result()

    with allure.step("Add and remove from favorites"):
        favorites_page.add_to_favorites()
        favorites_page.remove_from_favorites()

    with allure.step("Verify removed from favorites"):
        assert not favorites_page.is_favorite_active(), "Movie still in favorites"


@allure.story("UI Search Tests")
@allure.title("Search non-existent movie")
@pytest.mark.ui
@pytest.mark.order(6)
def test_ui_search_non_existent_movie(search_page: SearchPage):
    """Test search by non-existent movie."""
    with allure.step("Open Kinopoisk main page"):
        search_page.open(config["ui"].base_url)

    with allure.step("Search non-existent movie"):
        search_page.search_movie(config["test_data"].non_existent_movie)

    with allure.step("Verify no results or empty results"):
        # Kinopoisk shows "no results" or empty list
        assert not search_page.has_search_results() or search_page.has_no_results()
