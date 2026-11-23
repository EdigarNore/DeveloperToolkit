import asyncio

counter = 0

# Create an asynchronous lock
lock = asyncio.Lock()


async def increment_counter():
    global counter

    for _ in range(1000):
        async with lock:
            counter += 1

            # Simulate another coroutine getting a chance to run
            await asyncio.sleep(0)


async def main():

    tasks = [
        asyncio.create_task(increment_counter())
        for _ in range(5)
    ]

    await asyncio.gather(*tasks)

    print("Expected result:", 5000)
    print("Actual result:", counter)


if __name__ == "__main__":
    asyncio.run(main())
