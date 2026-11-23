import asyncio


async def download_file(filename, duration):
    print(f"Starting download: {filename}")

    await asyncio.sleep(duration)

    print(f"Finished download: {filename}")

    return f"{filename} downloaded successfully"


async def main():

    # Schedule tasks
    task1 = asyncio.create_task(
        download_file("document.pdf", 3)
    )

    task2 = asyncio.create_task(
        download_file("image.png", 2)
    )

    task3 = asyncio.create_task(
        download_file("video.mp4", 1)
    )

    # Wait for all tasks and collect results
    results = await asyncio.gather(
        task1,
        task2,
        task3
    )

    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
