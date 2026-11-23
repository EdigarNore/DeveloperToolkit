from concurrent.futures import ThreadPoolExecutor
import time


def process_task(task_name):
    print(f"{task_name} started.")

    time.sleep(2)

    print(f"{task_name} finished.")

    return f"{task_name} completed successfully."


def main():

    tasks = [
        "Task 1",
        "Task 2",
        "Task 3",
        "Task 4"
    ]

    with ThreadPoolExecutor(max_workers=3) as executor:

        futures = [
            executor.submit(process_task, task)
            for task in tasks
        ]

        for future in futures:
            result = future.result()
            print(result)


if __name__ == "__main__":
    main()
