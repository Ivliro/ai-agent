import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import available_functions
from functions.call_function import call_function

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

# call generate_content in loop
try:
    for i in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt),
        )
        
        if not response.function_calls and response.text:
            # print(response.text)
            break

        function_responses = []
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, args.verbose)
            # ... checks ...
            function_responses.append(function_call_result.parts[0])

        if not function_responses:
            raise Exception("no function responses generated, exiting.")

        messages.append(types.Content(role="user", parts=function_responses))

except Exception as e:
    print(f"Error generating response: {e}")
    # break

if response.usage_metadata is None:
    raise RuntimeError("response.usage_metadata is None")

if args.verbose:
    print(f'User prompt: {args.prompt}')
    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {response.usage_metadata.candidates_token_count}')

if response.function_calls:
    useful_list = []
    for function_call_part in response.function_calls:
        
        result = call_function(function_call_part, verbose=args.verbose)
        if not result.parts[0].function_response.response:
            raise Exception('fatal exception of some sort')
        useful_list.append(result.parts[0])
        if args.verbose:
            print(f"-> {result.parts[0].function_response.response}")
else:
    print(response.text)

def main():
    print("Hello from aiagent!")

if __name__ == "__main__":
    main()
