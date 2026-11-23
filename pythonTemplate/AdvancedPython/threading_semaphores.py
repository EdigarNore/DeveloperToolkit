import threading
import time

# Allow a maximum of 2 threads at a time
semaphore = threading.Semaphore(2)


def access_resource(name):
    print(f"{name} is waiting for access.")

    with semaphore:
        print(f"{name} is accessing the resource.")

        time.sleep(2)

        print(f"{name} has released the resource.")


threads = []

for number in range(1, 6):
    thread = threading.Thread(
        target=access_resource,
        args=(f"Thread {number}",)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


print("All threads have finished.")
