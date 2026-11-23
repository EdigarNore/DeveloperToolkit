import asyncio

# Allow a maximum of 2 coroutines at a time
semaphore = asyncio.Semaphore(2)


async def access_resource(name):
    print(f"{name} is waiting for access.")

    async with semaphore:
        print(f"{name} is accessing the resource.")

        await asyncio.sleep(2)

        print(f"{name} has released the resource.")


async def main():

    tasks = [
        asyncio.create_task(
            access_resource(f"Task {number}")
        )
        for number in range(1, 6)
    ]

    await asyncio.gather(*tasks)

    print("All tasks completed.")


if __name__ == "__main__":
    asyncio.run(main())
