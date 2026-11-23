import asyncio
from contextvars import ContextVar

# Create a context variable
user_name = ContextVar("user_name", default="Guest")


async def process_request(name):
    # Set a value for this task's context
    user_name.set(name)

    await asyncio.sleep(1)

    print(f"Processing request for: {user_name.get()}")


async def main():
    await asyncio.gather(
        process_request("Edgar"),
        process_request("Brian"),
        process_request("Sarah")
    )


asyncio.run(main())
