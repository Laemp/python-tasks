import asyncio

tickets = 1

async def buy():
    global tickets
    if tickets == 0:
        return False
    await asyncio.sleep(0)
    tickets -= 1
    return True

class TicketOffice:
    def __init__(self, tickets):
        self.tickets = tickets
        self.lock = asyncio.Lock()

    async def buy(self):
        async with self.lock:
            if self.tickets == 0:
                return False
            await asyncio.sleep(0)
            self.tickets -= 1
            return True

async def main():
    global tickets
    tickets = 1
    results = await asyncio.gather(buy(), buy())
    print("Сломанная касса:")
    print("results:", results)
    print("остаток билетов:", tickets)

    office = TicketOffice(5)
    results = await asyncio.gather(*(office.buy() for _ in range(20)))
    print("\nИсправленная касса:")
    print("успехов:", sum(results))
    print("остаток:", office.tickets)

asyncio.run(main())