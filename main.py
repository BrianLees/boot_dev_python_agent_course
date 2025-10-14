import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def main():
    args = sys.argv[1:]
    verbose = "--verbose" in args
    user_prompt = ""

    for user_input in args:
        if not user_input.startswith("--"):
            user_prompt = user_input

    if user_prompt == "":
        print("No prompt provided")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
   #  model = "gemini-2.0-flash-001"
    model = "gemini-2.0-flash-lite"
    messages = [types.Content(
        role="user", parts=[types.Part(text=user_prompt)])]

    response = client.models.generate_content(model=model, contents=messages)
    print(response.text)

    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(
            f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
