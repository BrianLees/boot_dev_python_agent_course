import os
from functions.config import FILE_SIZE_SEND_LIMIT
from google.genai import types


def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    absolute_path = os.path.abspath(full_path)

    if not absolute_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(absolute_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(absolute_path, "r") as f:
            file_content_string = f.read(FILE_SIZE_SEND_LIMIT + 1)
            if len(file_content_string) > FILE_SIZE_SEND_LIMIT:
                file_content_string = f'{file_content_string}...File "{file_path}" truncated at {FILE_SIZE_SEND_LIMIT} characters'
            return file_content_string
    except Exception as e:
        return f"Error: '{e}'"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to pull content from, relative to the working directory.",
            ),
        },
    ),
)

if __name__ == "__main__":
    print(get_file_content("calculator", "lorem.txt"))
