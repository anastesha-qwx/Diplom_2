import allure
import requests

from src.config import (
    DEFAULT_HEADERS,
    INGREDIENTS_URL,
    LOGIN_URL,
    ORDERS_URL,
    REGISTER_URL,
    USER_URL,
)


class ApiClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    @allure.step("POST /auth/register")
    def register(self, payload: dict):
        return self.session.post(REGISTER_URL, json=payload)

    @allure.step("POST /auth/login")
    def login(self, payload: dict):
        return self.session.post(LOGIN_URL, json=payload)

    @allure.step("DELETE /auth/user")
    def delete_user(self, access_token: str):
        headers = {"Authorization": access_token}
        return self.session.delete(USER_URL, headers=headers)

    @allure.step("GET /ingredients")
    def get_ingredients(self):
        return self.session.get(INGREDIENTS_URL)

    @allure.step("POST /orders")
    def create_order(self, ingredients: list | None, access_token: str | None = None):
        payload = {"ingredients": ingredients}
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        return self.session.post(ORDERS_URL, json=payload, headers=headers)
