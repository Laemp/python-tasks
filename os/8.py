import asyncio
import sys
from collections import deque
from contextlib import suppress


async def finish_task(coro):
    task = asyncio.create_task(coro)
    cancelled = False

    while not task.done():
        try:
            await asyncio.shield(task)
        except asyncio.CancelledError:
            cancelled = True

    return task.result(), cancelled


async def stop_process(proc):
    if proc.returncode is None:
        with suppress(ProcessLookupError):
            proc.kill()

    while await proc.stdout.read(4096):
        pass

    await proc.wait()


async def tails(jobs, limit, timeout):
    if type(limit) is not int or limit < 1:
        raise ValueError("limit должен быть положительным целым числом")

    if type(timeout) not in (int, float) or not 0 < timeout < float("inf"):
        raise ValueError("timeout должен быть положительным числом")

    semaphore = asyncio.Semaphore(limit)

    async def run_job(label, cmd):
        async with semaphore:
            proc, cancelled = await finish_task(
                asyncio.create_subprocess_exec(
                    *cmd,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.STDOUT
                )
            )

            lines = deque(maxlen=2)

            try:
                if cancelled:
                    raise asyncio.CancelledError()

                async with asyncio.timeout(timeout):
                    async for line in proc.stdout:
                        lines.append(line.decode("utf-8").rstrip("\r\n"))

                    code = await proc.wait()

                return label, code, list(lines)

            except TimeoutError:
                return label, None, []

            finally:
                _, cancelled = await finish_task(stop_process(proc))

                if cancelled:
                    raise asyncio.CancelledError()

    async with asyncio.TaskGroup() as group:
        tasks = [
            group.create_task(run_job(label, cmd))
            for label, cmd in jobs
        ]

    return [task.result() for task in tasks]


if __name__ == "__main__":
    py = [sys.executable, "-c"]
    job = ("pedal", py + ["for i in range(3): print(i)"])

    print(asyncio.run(tails([job], 1, 2)))