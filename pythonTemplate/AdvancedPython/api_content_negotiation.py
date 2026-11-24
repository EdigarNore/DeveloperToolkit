import json
import xml.etree.ElementTree as ET


def create_response(data, requested_format="json"):
    if requested_format == "json":
        return json.dumps(data, indent=4)

    elif requested_format == "xml":
        root = ET.Element("user")

        for key, value in data.items():
            element = ET.SubElement(root, key)
            element.text = str(value)

        return ET.tostring(
            root,
            encoding="unicode"
        )

    else:
        raise ValueError("Unsupported response format.")


def main():
    user = {
        "id": 101,
        "name": "Edgar",
        "role": "Developer"
    }

    print("JSON RESPONSE:")
    print(create_response(user, "json"))

    print("\nXML RESPONSE:")
    print(create_response(user, "xml"))


if __name__ == "__main__":
    main()
