import requests
from unittest.mock import patch, Mock


def release_state(base, run_id, sha):
    response = requests.get(
        f"{base}/runs/{run_id}",
        timeout=(2, 5)
    )

    if response.status_code != 200:
        return "UNKNOWN"

    data = response.json()

    if data.get("head_sha") != sha:
        return "UNKNOWN"

    status = data.get("status")
    conclusion = data.get("conclusion")

    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"

    if status == "completed" and conclusion in (
        "failure", "cancelled", "timed_out"
    ):
        return "HOLD"

    if status != "completed" or conclusion != "success":
        return "UNKNOWN"

    response = requests.get(
        f"{base}/api/v1/query",
        params={"query": 'up{job="robots"}'},
        timeout=(2, 5)
    )

    if response.status_code != 200:
        return "UNKNOWN"

    data = response.json()

    if data.get("status") != "success":
        return "UNKNOWN"

    metrics = data.get("data", {})

    if metrics.get("resultType") != "vector":
        return "UNKNOWN"

    rows = [
        item for item in metrics.get("result", [])
        if item.get("metric", {}).get("instance") == "robots-a"
    ]

    if len(rows) != 1:
        return "UNKNOWN"

    value = rows[0].get("value", [])

    if len(value) != 2:
        return "UNKNOWN"

    if value[1] == "1":
        return "READY"

    if value[1] == "0":
        return "HOLD"

    return "UNKNOWN"


if __name__ == "__main__":
    SHA = "abc123"

    with patch("requests.get") as mock:
        mock.side_effect = [
            Mock(
                status_code=200,
                json=lambda: {
                    "head_sha": SHA,
                    "status": "completed",
                    "conclusion": "success"
                }
            ),
            Mock(
                status_code=200,
                json=lambda: {
                    "status": "success",
                    "data": {
                        "resultType": "vector",
                        "result": [
                            {
                                "metric": {"instance": "robots-a"},
                                "value": [0, "1"]
                            }
                        ]
                    }
                }
            )
        ]

        base = "http://127.0.0.1:8765"
        print(release_state(base, 718, SHA))