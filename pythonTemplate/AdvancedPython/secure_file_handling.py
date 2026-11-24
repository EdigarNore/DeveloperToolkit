from pathlib import Path


UPLOAD_FOLDER = Path("uploads").resolve()


def save_uploaded_file(filename, content):
    # Extract only the filename, removing directory components.
    safe_name = Path(filename).name

    if not safe_name:
        raise ValueError("Invalid filename.")

    # Resolve the final path.
    destination = (UPLOAD_FOLDER / safe_name).resolve()

    # Ensure the destination stays inside the upload directory.
    if destination.parent != UPLOAD_FOLDER:
        raise ValueError("Invalid file location.")

    UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

    # Save the file without overwriting an existing one.
    with destination.open("xb") as file:
        file.write(content)

    print(f"File saved successfully: {destination.name}")


def main():
    filename = input("Enter filename: ")

    content = b"Example uploaded file content."

    try:
        save_uploaded_file(filename, content)

    except FileExistsError:
        print("A file with that name already exists.")

    except (ValueError, OSError) as error:
        print("File could not be saved:", error)


if __name__ == "__main__":
    main()
