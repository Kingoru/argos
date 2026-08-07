from core.ollama import OllamaClient
from core.memory.manager import MemoryManager


class ChatEngine:


    def __init__(
        self,
        agent
    ):

        self.agent = agent

        self.client = OllamaClient()

        self.memory = MemoryManager()

        self.history = []


        system_prompt = f"""
{agent.system_prompt}


Información conocida del usuario:

{self.memory.context()}
"""


        self.history.append(

            {

                "role": "system",

                "content": system_prompt

            }

        )



    def process_memory(
        self,
        message
    ):


        if message.startswith(
            "/remember "
        ):

            fact = message.replace(
                "/remember ",
                ""
            )


            self.memory.remember(
                fact
            )


            return "Lo recordaré."



        return None



    def send(
        self,
        message
    ):


        memory_response = self.process_memory(
            message
        )


        if memory_response:

            return memory_response



        self.history.append(

            {

                "role": "user",

                "content": message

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

                "role": "assistant",

                "content": answer

            }

        )


        return answer