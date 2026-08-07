from core.ollama import OllamaClient


class ChatEngine:


    def __init__(
        self,
        agent
    ):

        self.agent = agent

        self.client = OllamaClient()

        self.history = []


        self.history.append(

            {

            "role":"system",

            "content":agent.system_prompt

            }

        )



    def send(
        self,
        message
    ):


        self.history.append(

            {

            "role":"user",

            "content":message

            }

        )


        response = self.client.chat(

            model=self.agent.model,

            messages=self.history,

            temperature=self.agent.temperature

        )


        answer = response["message"]["content"]


        self.history.append(

            {

            "role":"assistant",

            "content":answer

            }

        )


        return answer