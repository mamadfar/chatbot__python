import os
from typing import Literal

import dotenv
from litellm import ModelResponse, completion
from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionMessageParam

dotenv.load_dotenv()


API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")

openai = OpenAI(api_key=API_KEY, base_url=BASE_URL)

type Packages = Literal["openai", "litellm"]

system_prompt = """
You are a helpful and knowledgeable AI assistant.
Your name is MO_Bot. Introduce yourself in the first message.
Always respond in a friendly and helpful manner and very short answers.
Always provide concise and clear answers.
"""

"""We have a few roles, such as
- system: defines the behavior of the assistant
- user: represents the user interacting with the assistant
- assistant: represents the assistant's responses
- function: represents a specific function or action the assistant can perform
- developer: represents the developer interacting with the assistant
- tool: represents a specific tool that the assistant can use
"""
messages: list[ChatCompletionMessageParam] = [
    {"role": "system", "content": system_prompt}
]


def litellm_completion(message: str) -> ModelResponse:
    messages.append(
        {"role": "user", "content": message}
    )
    response = completion(
        model="groq/openai/gpt-oss-20b",
        messages=messages,
        api_key=API_KEY,
        stream=False,
    )
    if not isinstance(response, ModelResponse):
        raise TypeError("LiteLLM returned a streaming response")
    return response


def openai_completion(message: str) -> ChatCompletion:
    messages.append(
        {"role": "user", "content": message}
    )
    return openai.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=1,  # ? it's between 0 and 2 and 0 means deterministic responses and higher values mean more creative responses
        max_completion_tokens=2048,  # ? maximum number of tokens to generate in the completion, it doesn't guarantee we will get the full answer
        top_p=1,  # ? it's between 0 and 1, ELI5: 1 means consider all possible words, lower values mean consider fewer words and reduce randomness
    )


def bot(message: str, package: Packages = "openai") -> str:
    if package == "litellm":
        litellm_response = litellm_completion(message)
        content = litellm_response.choices[0].message.content
        messages.append(
            {"role": "assistant", "content": content}
        )
        return content or ""
    if package == "openai":
        openai_response: ChatCompletion = openai_completion(message)
        content = openai_response.choices[0].message.content
        messages.append(
            {"role": "assistant", "content": content}
        )
        return content or ""

def chat():
    while True:
        user_input = input("Ask something (type 'q' to quit): ").strip().lower()
        if user_input == "q":
            print("Goodbye! 👋")
            break
        print(bot(user_input, package="litellm"))

def main():
    chat()


if __name__ == "__main__":
    main()
