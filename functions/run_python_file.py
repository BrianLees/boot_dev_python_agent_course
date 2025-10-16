import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    absolute_path = os.path.abspath(full_path)

    if not absolute_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(absolute_path):
        return f'Error: File "{file_path}" not found.'

    if not os.path.isfile(absolute_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    # if file_path.split('.')[-1] != "py":
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        finish = subprocess.run(
            [absolute_path, *args], timeout=30, capture_output=True, text=True, check=True)

        if finish is None:
            return "No output produced."
        if finish.returncode != 0:
            return f"Process exited with code {finish.returncode}"

        return f"STDOUT: {finish.stdout}", f"STDERR: {finish.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python script to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arguments to pass to the python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the python file.",
                ),
            ),
        },
        required=["file_path"],
    ),
)

if __name__ == "__main__":
    print(run_python_file("calculator", "main.py"))
    # print(run_python_file("calculator", "main.py", ["3 + 5"]))
    # print(run_python_file("calculator", "tests.py")) # has stderr output
