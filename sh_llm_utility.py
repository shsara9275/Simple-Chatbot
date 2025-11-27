"""
Dariush Tasdighi LLM utility module.
"""

import os
from dotenv import load_dotenv

EXIT_COMMANDS: list[str] = [
    "bye".strip().lower(),
    "exit".strip().lower(),
    "quit".strip().lower(),
]

KEY_NAME_ROLE = "role".strip().lower()
KEY_NAME_CONTENT = "content".strip().lower()
KEY_NAME_TEMPRETURE = "temperature".strip().lower()

ROLE_USER: str = "user".strip().lower()
ROLE_SYSTEM: str = "system".strip().lower()
ROLE_ASSISTANT: str = "assistant".strip().lower()

QUESTION_PROMPT: str = "User: "
MESSAGE_NO_CONTENT_RECEIVED: str = "[-] No content received!"


def get_key_value(key: str) -> str:
    """
    Get key value.
    """

    load_dotenv(override=True)

    value: str | None = os.getenv(key=key)

    if not value:
        print(f"[-] Key '{key}' not found or is empty!\n")
        exit()

    return value


if __name__ == "__main__":
    print("[-] This module is not meant to be run directly!")
