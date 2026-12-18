import asyncio

async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("limit must be >= 1")
    if not passengers:
        return [], 0

    sem = asyncio.Semaphore(limit)
    active = 0
    peak = 0

    async def goblin(name):
        nonlocal active, peak
        async with sem:
            active += 1
            if active > peak:
                peak = active
            try:
                await asyncio.sleep(0.1)
            finally:
                active -= 1
            return name

    tasks = [asyncio.create_task(goblin(p)) for p in passengers]
    arrived = [await t for t in tasks]
    return arrived, peak

async def main():
    passengers = ["Гоблин-" + str(i) for i in range(1, 9)]

    arrived, peak = await teleport_all(passengers, limit=3)
    print("arrived == passengers:", arrived == passengers)
    print("peak:", peak, "1 < peak <= 3:", 1 < peak <= 3)

    print("one:", await teleport_all(["Шаман"], limit=1))
    print("empty:", await teleport_all([], limit=3))

asyncio.run(main())