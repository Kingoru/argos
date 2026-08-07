from pathlib import Path


class PromptLoader:

    @staticmethod
    def load(category: str, name: str) -> str:

        path = Path("prompts") / category / f"{name}.txt"

        if not path.exists():
            raise FileNotFoundError(path)

        return path.read_text(
            encoding="utf8"
        )