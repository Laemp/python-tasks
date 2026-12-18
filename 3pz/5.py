import asyncio

scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
}

attempt_log = []

async def request(name, attempt):
    await asyncio.sleep(0.03)
    responses = scenarios[name]
    index = min(attempt - 1, len(responses) - 1)
    response = responses[index]
    if response == "ok":
        return "добыча: " + name
    elif response == "temporary":
        raise ConnectionError
    elif response == "forbidden":
        raise PermissionError

async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError("attempts must be >= 1")
    attempt_log.clear()
    last_error = None
    for attempt in range(1, attempts + 1):
        attempt_log.append(attempt)
        try:
            return await request(name, attempt)
        except ConnectionError as e:
            last_error = e
            if attempt < attempts:
                delay = base_delay * (2 ** (attempt - 1))
                await asyncio.sleep(delay)
        except (PermissionError, asyncio.CancelledError):
            raise
    raise last_error

async def main():
    try:
        result = await retry("сундук")
        print(result, "журнал:", attempt_log)
    except Exception as e:
        print(type(e).__name__, "журнал:", attempt_log)

    try:
        result = await retry("замок")
        print(result, "журнал:", attempt_log)
    except Exception as e:
        print(type(e).__name__, "журнал:", attempt_log)

    try:
        result = await retry("мост")
        print(result, "журнал:", attempt_log)
    except Exception as e:
        print(type(e).__name__, "журнал:", attempt_log)

asyncio.run(main())