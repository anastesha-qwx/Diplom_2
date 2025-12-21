import requests
from typing import Dict, List, Optional

from src.config import (
    DEFAULT_HEADERS,
    INGREDIENTS_URL,
    LOGIN_URL,
    ORDERS_URL,
    REGISTER_URL,
    USER_URL,
)


class ApiClient:
    

    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    

    def register(self, payload: Dict):
        
        return self.session.post(REGISTER_URL, json=payload)

    def login(self, payload: Dict):
        
        return self.session.post(LOGIN_URL, json=payload)

    def delete_user(self, access_token: Optional[str] = None):
       
        headers: Dict = {}
        if access_token:
            headers["Authorization"] = access_token
        return self.session.delete(USER_URL, headers=headers)

    

    def get_ingredients(self):
        
        return self.session.get(INGREDIENTS_URL)

    def create_order(
        self,
        ingredients: List[str] | None,
        access_token: Optional[str] = None,
    ):
        
        headers: Dict = {}
        if access_token:
            headers["Authorization"] = access_token

        payload = {"ingredients": ingredients or []}
        return self.session.post(ORDERS_URL, json=payload, headers=headers)
