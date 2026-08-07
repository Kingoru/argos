import requests

from core.config import config


class OllamaClient:

    def __init__(self):

        self.base_url = config.OLLAMA_URL

    def health(self):

        try:

            r = requests.get(
                f"{self.base_url}/api/tags",
                timeout=5
            )

            return r.status_code == 200

        except:

            return False

    def list_models(self):

        r = requests.get(
            f"{self.base_url}/api/tags"
        )

        r.raise_for_status()

        data = r.json()

        return data.get("models", [])

    def generate(
            self,
            model,
            prompt,
            stream=False
    ):

        payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream
        }

        r = requests.post(
            f"{self.base_url}/api/generate",
            json=payload
        )

        r.raise_for_status()

        return r.json()