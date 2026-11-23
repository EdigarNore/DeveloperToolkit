import asyncio


async def producer(queue):
    for item in ["Task 1", "Task 2", "Task 3"]:
        print(f"Producing: {item}")

        await queue.put(item)

        await asyncio.sleep(1)

    # Signal that no more items will be produced
    await queue.put(None)


async def consumer(queue):
    while True:
        item = await queue.get()

        try:
            if item is None:
                print("Consumer shutting down.")
                return

            print(f"Processing: {item}")

            await asyncio.sleep(2)

        finally:
            queue.task_done()


async def main():
    queue = asyncio.Queue()

    producer_task = asyncio.create_task(producer(queue))
    consumer_task = asyncio.create_task(consumer(queue))

    await producer_task
    await queue.join()
    await consumer_task

    print("All tasks processed.")


if __name__ == "__main__":
    asyncio.run(main())
