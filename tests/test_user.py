import allure
import pytest


@allure.feature("Создание пользователя")
class TestUserCreate:
    @allure.title("Создать уникального пользователя")
    def test_create_unique_user_success(self, api, user_data):
        r = api.register(user_data)
        assert r.status_code == 200
        body = r.json()
        assert body.get("success") is True
        assert "accessToken" in body
        assert "refreshToken" in body

        # подчистим за собой
        api.delete_user(body["accessToken"])

    @allure.title("Создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_403(self, api, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"],
        }
        r = api.register(payload)
        assert r.status_code == 403
        body = r.json()
        assert body.get("success") is False
        assert "exists" in body.get("message", "").lower()

    @allure.title("Создать пользователя без обязательного поля (email/password/name)")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_returns_403(self, api, user_data, missing_field):
        payload = dict(user_data)
        payload.pop(missing_field)

        r = api.register(payload)
        assert r.status_code == 403
        body = r.json()
        assert body.get("success") is False
        assert "required" in body.get("message", "").lower()
