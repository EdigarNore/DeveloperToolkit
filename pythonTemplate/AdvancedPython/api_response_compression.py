import gzip
import json


def compress_response(data):
    # Convert Python data into JSON bytes.
    json_data = json.dumps(data).encode("utf-8")

    # Compress the JSON data.
    compressed_data = gzip.compress(json_data)

    return json_data, compressed_data


def decompress_response(compressed_data):
    # Decompress the data.
    decompressed_data = gzip.decompress(compressed_data)

    # Convert JSON bytes back into Python data.
    return json.loads(decompressed_data.decode("utf-8"))


def main():
    users = [
        {"id": 1, "name": "Edgar", "role": "Developer"},
        {"id": 2, "name": "Brian", "role": "Designer"},
        {"id": 3, "name": "Teddy", "role": "Director"}
    ] * 100

    original, compressed = compress_response(users)

    print("Original size:", len(original), "bytes")
    print("Compressed size:", len(compressed), "bytes")

    restored_data = decompress_response(compressed)

    print("\nData restored successfully:", restored_data == users)


if __name__ == "__main__":
    main()
