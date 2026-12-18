import json
import urllib.request
from urllib.parse import urlencode
from unittest.mock import patch
from io import BytesIO


def free_total(base, section, phrase):
    params = urlencode({"section": section, "q": phrase})

    with urllib.request.urlopen(f"{base}/search?{params}", timeout=5) as response:
        data = json.load(response)

    return sum(item["amount"] for item in data["items"]
               if not item["reserved"])


if __name__ == "__main__":
    data = {
        "items": [
            {"amount": 28, "reserved": False},
            {"amount": 11, "reserved": True},
            {"amount": 5, "reserved": False}
        ]
    }

    with patch("urllib.request.urlopen") as mock:
        mock.return_value = BytesIO(json.dumps(data).encode())

        base = "http://127.0.0.1:8765"
        print(free_total(base, "Стол деталей", "набор для датчика"))