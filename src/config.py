import os

BASE_URL = os.getenv("SB_BASE_URL", "https://stellarburgers.education-services.ru")
API_URL = f"{BASE_URL}/api"

# Endpoints
INGREDIENTS_URL = f"{API_URL}/ingredients"
ORDERS_URL = f"{API_URL}/orders"

REGISTER_URL = f"{API_URL}/auth/register"
LOGIN_URL = f"{API_URL}/auth/login"
USER_URL = f"{API_URL}/auth/user"  

DEFAULT_HEADERS = {"Content-Type": "application/json"}


def get_base_url() -> str:
   
    return BASE_URL
