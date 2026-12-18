import asyncio

STOP = object()

async def parcels(n):
    for number in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield number

async def deliver(number):
    await asyncio.sleep(0.05)
    if number % 5 == 0:
        raise ValueError("посылка шипит")
    return number

async def worker(queue, result):
    while True:
        item = await queue.get()
        try:
            if item is STOP:
                return
            try:
                await deliver(item)
                result[item] = "OK"
            except ValueError:
                result[item] = "ERROR"
        finally:
            queue.task_done()

async def dispatch(n, workers=2, capacity=3):
    queue = asyncio.Queue(maxsize=capacity)
    result = {}
    async with asyncio.TaskGroup() as group:
        for _ in range(workers):
            group.create_task(worker(queue, result))
        async for number in parcels(n):
            await queue.put(number)
        for _ in range(workers):
            await queue.put(STOP)
        await queue.join()
    return result

async def main():
    result = await dispatch(12)
    assert len(result) == 12
    assert sorted(k for k, v in result.items() if v == "ERROR") == [5, 10]
    assert list(result.values()).count("OK") == 10
    print(result)
    print(await dispatch(0))

asyncio.run(main())