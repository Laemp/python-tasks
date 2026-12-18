import asyncio

members = [
    ("маг", 0.4, False),
    ("танк", 0.1, True),
    ("лекарь", 0.6, False),
]

async def prepare(name, delay, fail, started, cleaned):
    started.append(name)
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name} провалил подготовку")
        return name
    finally:
        cleaned.append(name)

async def run_raid(members):
    started = []
    cleaned = []
    results = []
    try:
        async with asyncio.TaskGroup() as group:
            tasks = [
                group.create_task(prepare(name, delay, fail, started, cleaned))
                for name, delay, fail in members
            ]
        results = [task.result() for task in tasks]
    except* RuntimeError as errors:
        for error in errors.exceptions:
            print("Ошибка:", error)
    return started, cleaned, results

async def main():
    started, cleaned, results = await run_raid(members)
    print("started:", started)
    print("cleaned:", cleaned)
    print(sorted(cleaned) == sorted(started))
    print(len(cleaned) == len(set(cleaned)))
    print("results после ошибки:", results)

    success_members = [
        ("маг", 0.4, False),
        ("танк", 0.1, False),
        ("лекарь", 0.6, False),
    ]
    started2, cleaned2, results2 = await run_raid(success_members)
    print("success results:", results2)

asyncio.run(main())