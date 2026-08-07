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

        return r.json()["models"]



    def generate(
        self,
        model,
        prompt
    ):

        payload = {

            "model": model,

            "prompt": prompt,

            "stream": False

        }


        r = requests.post(

            f"{self.base_url}/api/generate",

            json=payload

        )


        r.raise_for_status()

        return r.json()



    def chat(
        self,
        model,
        messages,
        temperature=0.3
    ):


        payload = {

            "model": model,

            "messages": messages,

            "stream": False,

            "options": {

                "temperature": temperature

            }

        }


        r = requests.post(

            f"{self.base_url}/api/chat",

            json=payload

        )


        r.raise_for_status()


        return r.json()