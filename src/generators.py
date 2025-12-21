import random
import string


def random_string(length: int = 10) -> str:
    return "".join(random.choice(string.ascii_letters) for _ in range(length))


def random_email() -> str:
    return f"test_{random_string(8).lower()}@yandex.ru"


def generate_user() -> dict:
    return {
        "email": random_email(),
        "password": f"{random_string(10)}!1",
        "name": f"User{random_string(6)}",
    }
