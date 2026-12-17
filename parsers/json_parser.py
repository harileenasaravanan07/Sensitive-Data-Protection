import json


def read_json_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return json.dumps(data, ensure_ascii=False, indent=4)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON file.")

    except UnicodeDecodeError:
        raise ValueError("File must use UTF-8 encoding.")