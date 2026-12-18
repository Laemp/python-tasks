import requests
from unittest.mock import patch


def free_places(base, item_id):
    response = requests.get(f"{base}/heats/{item_id}", timeout=(2, 5))

    if response.status_code == 404:
        return None

    response.raise_for_status()
    capacity = response.json()["capacity"]

    return max(0, capacity["total"] - capacity["taken"])


if __name__ == "__main__":
    with patch("requests.get") as mock:
        mock.return_value.status_code = 200
        mock.return_value.json.return_value = {
            "capacity": {"total": 24, "taken": 21}
        }

        base = "http://127.0.0.1:8765"
        print(free_places(base, 118))