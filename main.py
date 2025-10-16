import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def call_function(function_call_part, verbose=False):
    available_functions = {
        "run_python_file": run_python_file,
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "write_file": write_file
    }
    function_name = function_call_part.name
    args_to_use = function_call_part.args.copy()
    args_to_use["working_directory"] = './calculator'
    if verbose:
        print(
            f"Calling function: {function_name}({args_to_use})")
    else:
        print(f" - Calling function: {function_name}")

    try:
        function_to_call = available_functions.get(function_name)
        tool_response = function_to_call(**args_to_use)

        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": tool_response},
                )
            ],
        )
    except Exception:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"}
                )
            ],
        )


def main():
    args = sys.argv[1:]
    verbose = "--verbose" in args
    system_prompt = """
The main task of this system is to run the file main.py with a math problem.
For example: main.py "3 + 4" should then return a dictionary with a "result" of 7

The pkg directory holds the code that actually makes the calculator function. 
If you encounter a bug, look at the existing files before trying to add new files.

You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments (if none are passed, call without dont' prompt for more)
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons. When in doubt of which directory to search, use the current directory \".\"
"""

    # user_prompt = "explain how the calculator renders the result to the console"
    user_prompt = ""
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    for user_input in args:
        if not user_input.startswith("--"):
            user_prompt = user_input

    if user_prompt == "":
        print("No prompt provided")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    model = "gemini-2.0-flash-001"
    # model = "gemini-2.0-flash-lite"
    messages = [types.Content(
        role="user", parts=[types.Part(text=user_prompt)])]

    for i in range(0, 20):
        print(f"Starting iteration {i}")
        try:
            response = client.models.generate_content(
                model=model,
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
            if not response.function_calls:
                print(f"Final Response: {response.text}")
                break
        except Exception as e:
            raise Exception(f"Failed calling the model with {e}")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if response.function_calls is not None:
            for function_call in response.function_calls:
                tool_response = call_function(function_call, verbose=verbose)
                messages.append(types.Content(
                    parts=tool_response.parts, role="user"))

                if not tool_response.parts[0].function_response.response:
                    raise Exception("Bad tool response")
                # else:
                #     print(
                #         f"-> {tool_response.parts[0].function_response.response}")

        if verbose:
            print(f"User prompt: {user_prompt}")
            print(
                f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(
                f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
