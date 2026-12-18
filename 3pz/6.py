import asyncio
import time

def stamp_report():
    time.sleep(0.6)
    return "справка: дракон жив"

async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)

async def main_old():
    print("--- Старый вариант ---")
    start = time.perf_counter()
    task = asyncio.create_task(pulse())
    report = stamp_report()
    await task
    print(report)
    print(f"время: {time.perf_counter() - start:.2f} с")

async def main_fixed():
    print("--- Исправленный вариант ---")
    start = time.perf_counter()
    task = asyncio.create_task(pulse())
    report = await asyncio.to_thread(stamp_report)
    await task
    print(report)
    print(f"время: {time.perf_counter() - start:.2f} с")

async def main():
    await main_old()
    await main_fixed()

asyncio.run(main())