import logging

import pytest

from src.api_client import ApiClient
from src.generators import generate_user

logger = logging.getLogger(__name__)


@pytest.fixture
def user_data():
    
    return generate_user()


@pytest.fixture
def registered_user(user_data):
    
    api = ApiClient()

    r = api.register(user_data)
    if r.status_code != 200:
        pytest.fail(f"Register failed: {r.status_code} {r.text}")

    body = r.json()
    if body.get("success") is not True:
        pytest.fail(f"Register failed: success != True. Body: {body}")

    access_token = body.get("accessToken")
    if not access_token:
        pytest.fail(f"Register failed: no accessToken. Body: {body}")

    result = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": access_token,
        "refreshToken": body.get("refreshToken"),
    }

    yield result

    
    try:
        resp = api.delete_user(access_token)
        if resp.status_code != 202:
            logger.warning("Delete user failed: %s %s", resp.status_code, resp.text)
    except Exception:
        logger.exception("Delete user raised exception")


@pytest.fixture
def ingredient_ids():
    
    api = ApiClient()

    r = api.get_ingredients()
    if r.status_code != 200:
        pytest.fail(f"Ingredients failed: {r.status_code} {r.text}")

    body = r.json()
    if body.get("success") is not True:
        pytest.fail(f"Ingredients failed: success != True. Body: {body}")

    data = body.get("data", [])
    ids = [item.get("_id") for item in data if item.get("_id")]

    if not ids:
        pytest.fail("No ingredient ids found in response")

    return ids
