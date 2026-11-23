import asyncio


async def worker(event):
    print("Worker is waiting for the event.")

    await event.wait()

    print("Event received! Worker is now proceeding.")


async def controller(event):
    print("Controller is preparing the task.")

    await asyncio.sleep(3)

    print("Controller signals that the task can proceed.")

    event.set()


async def main():

    event = asyncio.Event()

    worker_task = asyncio.create_task(worker(event))
    controller_task = asyncio.create_task(controller(event))

    await asyncio.gather(worker_task, controller_task)

    print("All tasks completed.")


if __name__ == "__main__":
    asyncio.run(main())
