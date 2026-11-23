
import shutil
from pathlib import Path


def manage_files():
    original = Path("notes.txt")
    copied = Path("notes_copy.txt")
    moved = Path("notes_moved.txt")

    try:
        if not original.exists():
            print("Original file does not exist.")
            return

        # Copy the file
        shutil.copy2(original, copied)
        print("File copied successfully!")

        # Move the copied file
        shutil.move(str(copied), str(moved))
        print("File moved successfully!")

        # Delete the moved file
        moved.unlink()
        print("File deleted successfully!")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    manage_files()
