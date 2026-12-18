import requests
from unittest.mock import patch


def compare_copy(base, key, old_tag):
    headers = {}

    if old_tag is not None:
        headers["If-None-Match"] = old_tag

    response = requests.head(
        f"{base}/assets/{key}",
        headers=headers,
        timeout=(2, 5)
    )

    if response.status_code == 304:
        return ("SAME", old_tag)

    if response.status_code == 200:
        return ("NEW", response.headers["ETag"])

    if response.status_code == 404:
        return ("MISSING", None)

    if response.status_code == 403:
        return ("UNKNOWN", None)

    response.raise_for_status()


if __name__ == "__main__":
    with patch("requests.head") as mock:
        mock.return_value.status_code = 200
        mock.return_value.headers = {"ETag": '"robots-v2"'}

        base = "http://127.0.0.1:8765"
        print(compare_copy(base, "bracket.pdf", '"robots-v1"'))