class FileManager:

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("Opening file...")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exception_type, exception_value, traceback):
        print("Closing file...")

        if self.file:
            self.file.close()

        return False


with FileManager("custom_example.txt", "w") as file:
    file.write("This is my custom context manager!")

print("File operation completed.")
