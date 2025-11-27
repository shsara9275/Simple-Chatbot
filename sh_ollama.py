"""
Dariush Tasdighi Ollama module.
"""

from ollama import Client
from ollama import ChatResponse
import sh_llm_utility as utility

TEMPERATURE: float = 0.7
MODEL_NAME: str = "gemma3:1b".strip().lower()
HOST: str = "http://127.0.0.1:11434".strip().lower()

SYSTEM_PROMPT: str = "You are a helpful AI assistant."

SYSTEM_MESSAGE: dict = {
    utility.KEY_NAME_ROLE: utility.ROLE_SYSTEM,
    utility.KEY_NAME_CONTENT: SYSTEM_PROMPT,
}


def chat(
    messages: list[dict],
    host: str = HOST,
    think: bool = False,
    model_name: str = MODEL_NAME,
    temperature: float = TEMPERATURE,
) -> str | None:
    """
    Chat function.
    """

    client = Client(
        host=host,
    )

    chat_completion: ChatResponse = client.chat(
        think=think,
        stream=False,
        model=model_name,
        messages=messages,
        options={utility.KEY_NAME_TEMPRETURE: temperature},
    )

    assistant_answer: str | None = chat_completion.message.content

    return assistant_answer


if __name__ == "__main__":
    print("[-] This module is not meant to be run directly!")
