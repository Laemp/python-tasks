import requests
from unittest.mock import patch


def open_ticket(base, ref, text):
    response = requests.post(
        f"{base}/tickets",
        json={"ref": ref, "text": text},
        timeout=(2, 5)
    )

    if response.status_code == 409:
        return response.json()["existing_id"]

    response.raise_for_status()

    return response.json()["id"]


if __name__ == "__main__":
    with patch("requests.post") as mock:
        mock.return_value.status_code = 201
        mock.return_value.json.return_value = {"id": 1218}

        base = "http://127.0.0.1:8765"
        print(open_ticket(base, 418, "На линии старта сбился датчик"))