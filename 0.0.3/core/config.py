import os
from dotenv import load_dotenv


class Config:
    def __init__(self):
        load_dotenv()

        self.OLLAMA_URL = os.getenv(
            "OLLAMA_URL",
            "http://localhost:11434"
        )

        self.DEFAULT_MODEL = os.getenv(
            "DEFAULT_MODEL",
            "qwen3-coder:30b"
        )

        self.LOG_LEVEL = os.getenv(
            "LOG_LEVEL",
            "INFO"
        )


config = Config()