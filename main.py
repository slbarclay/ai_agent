import os
import argparse
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)



def main():
    print("Hello from bootdev-agent!")

    if api_key == None:
        raise RuntimeError("API Key not found")

    parser = argparse.ArgumentParser(description="Prompt")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for i in range(20):

        response = client.chat.completions.create(
            model = "openrouter/free",
            messages = messages,
            tools = available_functions,
        )

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                message_result = call_function(tool_call, args.verbose)
                messages.append(message_result)

                if not message_result["content"]:
                    raise Exception("Content is empty")

                if args.verbose == True:
                    print(f"-> {message_result['content']}")
        else:
            print(f'{message.content}')
            return

        if response.usage != None:
            if args.verbose == True:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")
        else:
            raise RuntimeError("API Failure")

    print("Error: Number of attempts exceeded without reults")
    sys.exit(1)



if __name__ == "__main__":
    main()
