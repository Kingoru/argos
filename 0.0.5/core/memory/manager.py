from core.memory.providers.json_provider import JsonProvider


class MemoryManager:


    def __init__(self):

        self.provider = JsonProvider()



    def remember(
        self,
        fact
    ):

        self.provider.add_fact(
            fact
        )



    def facts(self):

        return self.provider.get_facts()



    def context(self):

        text = ""

        for fact in self.facts():

            text += "- " + fact + "\n"

        return text