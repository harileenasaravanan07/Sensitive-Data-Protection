
import csv


def read_csv_file(file_path):
    try:
        with open(
            file_path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            content = file.read()

        # Validate CSV structure without changing its contents
        rows = csv.reader(content.splitlines(), strict=True)
        list(rows)

        return content

    except FileNotFoundError:
        raise ValueError("CSV file not found.")

    except csv.Error:
        raise ValueError("Invalid CSV file.")

    except UnicodeDecodeError:
        raise ValueError("CSV file must use UTF-8 encoding.")
