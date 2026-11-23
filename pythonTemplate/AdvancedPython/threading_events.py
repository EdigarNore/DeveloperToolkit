import threading
import time

# Create an event
event = threading.Event()


def worker():
    print("Worker is waiting for permission.")

    event.wait()

    print("Permission received! Worker is proceeding.")


def controller():
    print("Controller is preparing the task.")

    time.sleep(3)

    print("Controller gives permission.")

    event.set()


worker_thread = threading.Thread(target=worker)
controller_thread = threading.Thread(target=controller)

worker_thread.start()
controller_thread.start()

worker_thread.join()
controller_thread.join()

print("All threads completed.")
