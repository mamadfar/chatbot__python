import os
from typing import Literal

import dotenv
from litellm import ModelResponse, completion
from openai import OpenAI
from openai.types.chat import ChatCompletion

dotenv.load_dotenv()


API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")

openai = OpenAI(api_key=API_KEY, base_url=BASE_URL)

type Packages = Literal["openai", "litellm"]


def litellm_completion(message: str) -> ModelResponse:
    response = completion(
        model="groq/openai/gpt-oss-20b",
        messages=[{"role": "user", "content": message}],
        api_key=API_KEY,
        stream=False,
    )
    if not isinstance(response, ModelResponse):
        raise TypeError("LiteLLM returned a streaming response")
    return response

def openai_completion(message: str) -> ChatCompletion:
    return openai.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": message}],
        temperature=1,  # ? it's between 0 and 2 and 0 means deterministic responses and higher values mean more creative responses
        max_completion_tokens=2048,  # ? maximum number of tokens to generate in the completion, it doesn't guarantee we will get the full answer
        top_p=1,  # ? it's between 0 and 1, ELI5: 1 means consider all possible words, lower values mean consider fewer words and reduce randomness
    )


def bot(message: str, package: Packages = "openai") -> str:
    if package == "litellm":
        litellm_response = litellm_completion(message)
        return litellm_response.choices[0].message.content or ""
    if package == "openai":
        openai_response: ChatCompletion = openai_completion(message)
        return openai_response.choices[0].message.content or ""


def main():
    user_input = input("Ask something: ")
    # print(bot(user_input))
    print(bot(user_input, package="litellm"))


if __name__ == "__main__":
    main()
