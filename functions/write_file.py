import os
from datetime import datetime


def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    absolute_path = os.path.abspath(full_path)

    if not absolute_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    try:
        os.makedirs(os.path.dirname(absolute_path), exist_ok=True)

        with open(absolute_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    print(write_file("output", "test_write.txt",
          f"We did it! - again {datetime.now()}"))
