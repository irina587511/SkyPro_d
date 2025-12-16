"""API tests for Kinopoisk API."""

import pytest
import allure
import requests
from config.settings import config
from typing import Dict, Any


@pytest.mark.api
@allure.story("API Positive Tests")
@allure.title("Search movie by title")
def test_api_search_movie_by_title():
    """Test movie search by title."""
    url = f"{config['api'].base_url}/movie/search"
    params = {
        "page": 1,
        "limit": 10,
        "query": "king"
    }
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, params=params, headers=headers)

    with allure.step("Verify response"):
        assert response.status_code == 200
        assert "docs" in response.json()


@pytest.mark.api
@allure.story("API Positive Tests")
@allure.title("Search movie by ID")
def test_api_get_movie_by_id():
    """Test get movie by ID."""
    url = f"{config['api'].base_url}/movie/{config['api'].movie_id}"
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, headers=headers)

    with allure.step("Verify response"):
        assert response.status_code == 200
        assert response.json()["id"] == config["api"].movie_id


@pytest.mark.api
@allure.story("API Positive Tests")
@allure.title("Search person by name")
def test_api_search_person():
    """Test search person by name."""
    url = f"{config['api'].base_url}/person/search"
    params = {
        "page": 1,
        "limit": 10,
        "query": "Keanu Reeves"
    }
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, params=params, headers=headers)

    with allure.step("Verify response"):
        assert response.status_code == 200
        assert len(response.json()["docs"]) > 0


@pytest.mark.api
@allure.story("API GraphQL Tests")
@allure.title("Add movie to favorites (GraphQL)")
def test_api_add_movie_favorite():
    """Test GraphQL add movie to favorites."""
    url = f"{config['api'].graphql_url}?operationName=SetMovieFavorite"
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://www.kinopoisk.ru"
    }
    payload = {
        "query": "mutation SetMovieFavorite($movieId: Long!) { movie { favorite { set(input: {movieId: $movieId}) { status error { message __typename } __typename } __typename } __typename } }",
        "variables": {"movieId": config['api'].movie_id}
    }

    with allure.step("Send POST GraphQL request"):
        response = requests.post(url, json=payload, headers=headers)

    with allure.step("Verify response"):
        assert response.status_code == 200


@pytest.mark.api
@allure.story("API GraphQL Tests")
@allure.title("Remove movie from favorites (GraphQL)")
def test_api_remove_movie_favorite():
    """Test GraphQL remove movie from favorites."""
    url = f"{config['api'].graphql_url}?operationName=RemoveMovieFavorite"
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://www.kinopoisk.ru"
    }
    payload = {
        "query": "mutation RemoveMovieFavorite($movieId: Long!) { movie { favorite { remove(input: {movieId: $movieId}) { status error { message __typename } __typename } __typename } __typename } }",
        "variables": {"movieId": config['api'].movie_id}
    }

    with allure.step("Send POST GraphQL request"):
        response = requests.post(url, json=payload, headers=headers)

    with allure.step("Verify response"):
        assert response.status_code == 200


@pytest.mark.api
@allure.story("API Negative Tests")
@allure.title("Request without API key")
def test_api_request_without_key():
    """Test API request without key."""
    url = f"{config['api'].base_url}/movie/search"
    params = {"page": 1, "limit": 10, "query": "king"}

    with allure.step("Send GET request without key"):
        response = requests.get(url, params=params)

    with allure.step("Verify 401 Unauthorized"):
        assert response.status_code == 401


@pytest.mark.api
@allure.story("API Negative Tests")
@allure.title("Movie with non-existent ID")
def test_api_non_existent_movie_id():
    """Test movie with invalid ID."""
    url = f"{config['api'].base_url}/movie/5089022222222"
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, headers=headers)

    with allure.step("Verify 400 Bad Request"):
        assert response.status_code == 400


@pytest.mark.api
@allure.story("API Negative Tests")
@allure.title("Movie ID less than 250")
def test_api_movie_id_less_250():
    """Test movie ID less than 250."""
    url = f"{config['api'].base_url}/movie/1"
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, headers=headers)

    with allure.step("Verify 400 Bad Request"):
        assert response.status_code == 400


@pytest.mark.api
@allure.story("API Search Tests")
@allure.title("Search non-existent movie")
def test_api_search_non_existent_movie():
    """Test search non-existent movie."""
    url = f"{config['api'].base_url}/movie/search"
    params = {
        "page": 1,
        "limit": 10,
        "query": "fkjhskfjhgbtkgiglfdiwebwivhgnkb"
    }
    headers = {
        "accept": "application/json",
        "X-API-KEY": config["api"].api_key
    }

    with allure.step("Send GET request"):
        response = requests.get(url, params=params, headers=headers)

    with allure.step("Verify 200 with empty results"):
        assert response.status_code == 200
        assert len(response.json()["docs"]) == 0
