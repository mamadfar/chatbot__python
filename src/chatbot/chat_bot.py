
from typing import Literal

import dotenv
import os
from litellm import completion, Response
from openai import OpenAI, APIResponse

dotenv.load_dotenv()


API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")

openai = OpenAI(api_key=API_KEY, base_url=BASE_URL)

type Packages = Literal["openai", "litellm"]


def bot(message: str, package: Packages = "openai") -> str:
    response = None
    if package == "litellm":
        response: Response = completion(
            model="groq/gpt-oss-20b",
            messages=[
                {"role": "user", "content": message}
            ],
            api_key=API_KEY
        )
        return response.output_text
    if package == "openai":
        response = openai.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content


def main():
    user_input = input('Ask something: ')
    print(bot(user_input))
    print(bot(user_input, package="litellm"))


if __name__ == "__main__":
    main()
