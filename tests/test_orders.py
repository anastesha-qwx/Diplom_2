import allure

from src.api_client import ApiClient


@allure.feature("Создание заказа")
class TestOrders:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, api: ApiClient, registered_user: dict, ingredient_ids):
        token = registered_user["accessToken"]
        ingredients = ingredient_ids[:2]

        r = api.create_order(ingredients=ingredients, access_token=token)
        assert r.status_code == 200
        body = r.json()
        assert body.get("success") is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, api: ApiClient, ingredient_ids):
        ingredients = ingredient_ids[:2]

        r = api.create_order(ingredients=ingredients, access_token=None)
        assert r.status_code == 200
        body = r.json()
        assert body.get("success") is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, api: ApiClient, ingredient_ids):
        r = api.create_order(ingredients=ingredient_ids[:2])
        assert r.status_code == 200
        body = r.json()
        assert body.get("success") is True

    @allure.title("Создание заказа без ингредиентов возвращает 400")
    def test_create_order_without_ingredients_returns_400(self, api: ApiClient):
        r = api.create_order(ingredients=[])
        assert r.status_code == 400
        body = r.json()
        assert body.get("success") is False
        assert "ingredient" in body.get("message", "").lower()

    @allure.title("Создание заказа с неверным хешем ингредиентов возвращает 500")
    def test_create_order_with_invalid_ingredients_returns_500(self, api: ApiClient):
        r = api.create_order(ingredients=["123"])
        assert r.status_code == 500
