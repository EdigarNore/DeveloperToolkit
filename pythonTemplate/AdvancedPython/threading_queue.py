import threading
import queue
import time

# Create a thread-safe queue
task_queue = queue.Queue()


def producer():
    tasks = ["Task 1", "Task 2", "Task 3", "Task 4"]

    for task in tasks:
        print(f"Producing: {task}")

        task_queue.put(task)

        time.sleep(1)

    # Signal that production is complete
    task_queue.put(None)


def consumer():
    while True:
        task = task_queue.get()

        try:
            if task is None:
                print("Consumer shutting down.")
                return

            print(f"Processing: {task}")

            time.sleep(2)

        finally:
            task_queue.task_done()


producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

producer_thread.start()
consumer_thread.start()

producer_thread.join()

# Wait for all queued tasks, including the shutdown signal
task_queue.join()

consumer_thread.join()

print("All tasks processed.")
