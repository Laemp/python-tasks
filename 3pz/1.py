import asyncio
import time

async def brew(name, delay):
    print(f"Готовим {name}...")
    await asyncio.sleep(delay)
    print(f"{name} готов")
    return name

async def make_order(order, concurrent=False):
    if not order:
        return []
    if concurrent:
        tasks = [asyncio.create_task(brew(name, delay)) for name, delay in order]
        return [await task for task in tasks]
    else:
        results = []
        for name, delay in order:
            results.append(await brew(name, delay))
        return results

async def main():
    order = [("эспрессо", 0.3), ("чай", 0.2), ("какао", 0.4)]

    start = time.perf_counter()
    seq_result = await make_order(order, concurrent=False)
    seq_time = time.perf_counter() - start
    print(f"Последовательно: {seq_result}, время: {seq_time:.2f} с")

    start = time.perf_counter()
    conc_result = await make_order(order, concurrent=True)
    conc_time = time.perf_counter() - start
    print(f"Параллельно: {conc_result}, время: {conc_time:.2f} с")

    print("Пустой заказ:", await make_order([], concurrent=True))

asyncio.run(main())