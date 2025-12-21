import allure

from src.api_client import ApiClient


@allure.feature("Логин пользователя")
class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, registered_user):
        api = ApiClient()

        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
        }
        r = api.login(payload)

        assert r.status_code == 200
        body = r.json()
        assert body.get("success") is True
        assert "accessToken" in body

    @allure.title("Вход с неверным логином и паролем")
    def test_login_wrong_credentials_returns_401(self):
        api = ApiClient()

        payload = {"email": "nope@yandex.ru", "password": "wrong_password"}
        r = api.login(payload)

        assert r.status_code == 401
        body = r.json()
        assert body.get("success") is False
        assert "incorrect" in body.get("message", "").lower()
