import asyncio


async def slow_operation():
    print("Operation started.")

    await asyncio.sleep(5)

    return "Operation completed successfully."


async def main():

    try:
        result = await asyncio.wait_for(
            slow_operation(),
            timeout=2
        )

        print(result)

    except asyncio.TimeoutError:
        print("Operation took too long and was cancelled.")

    print("Application continues running.")


if __name__ == "__main__":
    asyncio.run(main())
