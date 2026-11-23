
from pathlib import Path


def manage_paths():
    file_path = Path("notes.txt")

    print("File name:", file_path.name)
    print("File extension:", file_path.suffix)
    print("File exists:", file_path.exists())

    folder_path = Path("student_records")

    folder_path.mkdir(exist_ok=True)

    print("Directory:", folder_path.resolve())


if __name__ == "__main__":
    manage_paths()
