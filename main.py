import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API key not find from env file.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

content_resp_obj = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
)
prompt_tokens = content_resp_obj.usage_metadata.prompt_token_count
candidate_tokens = content_resp_obj.usage_metadata.candidates_tokens_details

for _ in range(10):
    content_resp_obj = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )
    prompt_tokens = content_resp_obj.usage_metadata.prompt_token_count
    candidate_tokens = content_resp_obj.usage_metadata.candidates_tokens_details
    if args.verbose:
        print(f"""
        User prompt: {args.user_prompt}
        Prompt tokens: {prompt_tokens}
        Response tokens: {candidate_tokens}
        Response:
        {content_resp_obj.text}""")

    if not content_resp_obj.function_calls:
            print(content_resp_obj.text)
            break
    
    
    function_call_results = []
    for obj in content_resp_obj.function_calls:
        if args.verbose:
            print(f"-> Calling: {obj.name}({obj.args})")

        function_call_result = call_function(obj)
        if not function_call_result.parts:
            raise Exception("Invalid output.")
        if not function_call_result.parts[0].function_response:
            raise Exception("No function response object.")
        if not function_call_result.parts[0].function_response.response:
            raise Exception("No function response.")

        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        function_call_results.append(function_call_result.parts[0])
    messages.append(content_resp_obj.candidates[0].content)
    messages.append(types.Content(role="tool", parts=function_call_results))
else:
    print("Agent reached max iterations without retrieving answer.")



    





