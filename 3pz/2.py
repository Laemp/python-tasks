import asyncio

async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name)
    return (name, gold)

async def collect_report(routes):
    finished = []
    report = await asyncio.gather(*(scout(name, delay, gold, finished) for name, delay, gold in routes))
    return report, finished

async def main():
    routes = [
        ("Борис", 0.30, 40),
        ("Кот", 0.05, 7),
        ("Зоя", 0.15, 25),
    ]

    report, finished = await collect_report(routes)
    print("report:", report)
    print("finished:", finished)
    print("sorted(finished):", sorted(finished))

    print("empty:", await collect_report([]))

    finished_exp = []
    task = asyncio.create_task(scout("Тест", 0.01, 0, finished_exp))
    await task
    await task
    print("experiment finished:", finished_exp)

asyncio.run(main())