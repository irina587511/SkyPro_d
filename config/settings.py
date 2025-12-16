"""Configuration settings for Kinopoisk tests."""

from dataclasses import dataclass

@dataclass
class ApiConfig:
    """API configuration."""
    base_url: str = "https://api.poiskkino.dev/v1.4"
    graphql_url: str = "https://graphql.kinopoisk.ru/graphql/"
    api_key: str = "27HS79C-JMNMKVM-MKKCCNK-D7H6NTR"  # Получите на https://kinopoiskapiunofficial.tech/
    movie_id: int = 5089022  # ID фильма для тестов (из Postman)

@dataclass
class UiConfig:
    """UI configuration."""
    base_url: str = "https://www.kinopoisk.ru"
    timeout: int = 10
    implicit_wait: int = 5

@dataclass
class TestData:
    """Test data."""
    valid_login: str = "testuser@yopmail.com"
    valid_password: str = "TestPass123!"
    invalid_login: str = "invalid@yopmail.com"
    invalid_password: str = "wrongpass"
    search_movie: str = "king"
    search_actor: str = "Keanu Reeves"
    non_existent_movie: str = "fkjhskfjhgbtkgiglfdiwebwivhgnkb"

config = {
    "api": ApiConfig(),
    "ui": UiConfig(),
    "test_data": TestData()
}
