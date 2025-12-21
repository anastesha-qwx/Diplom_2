import logging
from typing import Generator, List

import pytest

from src.api_client import ApiClient
from src.generators import generate_user

logger = logging.getLogger(__name__)


@pytest.fixture
def api() -> ApiClient:
   
    return ApiClient()


@pytest.fixture
def user_data() -> dict:
    
    return generate_user()


@pytest.fixture
def registered_user(api: ApiClient, user_data: dict) -> Generator[dict, None, None]:
   
    r = api.register(user_data)
    if r.status_code != 200:
        
        raise RuntimeError(f"Register failed: {r.status_code} {r.text}")
    body = r.json()
    access_token = body.get("accessToken")
    refresh_token = body.get("refreshToken")
    if not access_token:
        raise RuntimeError(f"Register failed: no accessToken in response: {body}")

    result = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": access_token,
        "refreshToken": refresh_token,
    }

    
    yield result

   
    try:
        resp = api.delete_user(access_token)
        if resp.status_code != 202:
            logger.warning("Delete user failed: %s %s", resp.status_code, resp.text)
    except Exception:
        logger.exception("Delete user raised exception")


@pytest.fixture
def ingredient_ids(api: ApiClient) -> List[str]:
    
    r = api.get_ingredients()
    if r.status_code != 200:
        raise RuntimeError(f"Ingredients failed: {r.status_code} {r.text}")
    body = r.json()
    data = body.get("data", [])
    ids = [item.get("_id") for item in data if item.get("_id")]
    if not ids:
        raise RuntimeError("No ingredient ids found in response")
    return ids
