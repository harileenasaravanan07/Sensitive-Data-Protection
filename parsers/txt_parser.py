
def read_txt_file(file_path):

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print("Error: File not found.")
        return ""

    except Exception as error:
        print("Error reading file:", error)
        return ""
