import pytest

from src.api_client import ApiClient
from src.generators import generate_user


@pytest.fixture
def api():
    return ApiClient()


@pytest.fixture
def user_data():
    return generate_user()


@pytest.fixture
def registered_user(api, user_data):
    r = api.register(user_data)
    assert r.status_code == 200, f"Register failed: {r.status_code} {r.text}"
    body = r.json()
    assert body.get("success") is True

    access_token = body.get("accessToken")
    assert access_token, "No accessToken in response"

    result = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": access_token,
        "refreshToken": body.get("refreshToken"),
    }

    yield result

    api.delete_user(access_token)


@pytest.fixture
def ingredient_ids(api):
    r = api.get_ingredients()
    assert r.status_code == 200, f"Ingredients failed: {r.status_code} {r.text}"
    body = r.json()
    assert body.get("success") is True

    data = body.get("data", [])
    ids = [item.get("_id") for item in data if item.get("_id")]
    assert ids, "No ingredient ids found"
    return ids
