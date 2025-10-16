import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        absolute_path = os.path.abspath(full_path)

        if not absolute_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(absolute_path):
            return f'Error: "{directory}" is not a directory'

        output = []
        file_list = os.listdir(absolute_path)
        for file in file_list:
            if "__pycache__" in file:
                continue
            file_path = f"{absolute_path}/{file}"
            is_dir = os.path.isdir(file_path)
            size = os.path.getsize(file_path)
            output.append(
                f" - {file_path}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

if __name__ == "__main__":
    print(get_files_info("functions", "."))
