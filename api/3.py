import requests
from unittest.mock import patch, Mock


def missing_numbers(base, first, last):
    numbers = set()
    page = 1

    while page is not None:
        response = requests.get(
            f"{base}/feed",
            params={"page": page},
            timeout=(2, 5)
        )

        response.raise_for_status()
        data = response.json()

        for item in data["items"]:
            numbers.add(item["number"])

        page = data["next_page"]

    return sorted(set(range(first, last + 1)) - numbers)


if __name__ == "__main__":
    with patch("requests.get") as mock:
        mock.side_effect = [
            Mock(json=lambda: {
                "items": [{"number": 28}, {"number": 30}],
                "next_page": 2
            }),
            Mock(json=lambda: {
                "items": [{"number": 30}, {"number": 32}, {"number": 36}],
                "next_page": None
            })
        ]

        base = "http://127.0.0.1:8765"
        print(missing_numbers(base, 28, 32))