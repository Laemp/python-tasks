from collections import deque


def last_events(path, limit):
    if not isinstance(limit, int) or limit < 0:
        raise ValueError("limit должен быть неотрицательным целым числом")

    if limit == 0:
        return []

    events = deque(maxlen=limit)

    with open(path, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            line = line.strip()

            if not line.startswith("LAP:"):
                continue

            message = line.split(":", 1)[1].strip()

            if message:
                events.append((number, message))

    return list(events)


if __name__ == "__main__":
    print(last_events("events.txt", 2))