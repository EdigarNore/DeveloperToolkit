import threading
import time


def download_file(filename):
    print(f"Downloading {filename}...")

    time.sleep(2)

    print(f"{filename} downloaded successfully.")


# Create multiple threads
files = ["document.pdf", "image.png", "video.mp4"]

threads = []

for filename in files:
    thread = threading.Thread(
        target=download_file,
        args=(filename,)
    )

    threads.append(thread)
    thread.start()


# Wait for all threads to finish
for thread in threads:
    thread.join()


print("All downloads completed.")
