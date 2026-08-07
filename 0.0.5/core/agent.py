class Agent:

    def __init__(
        self,
        name,
        agent_type,
        model,
        temperature,
        system_prompt
    ):

        self.name = name
        self.type = agent_type
        self.model = model
        self.temperature = temperature
        self.system_prompt = system_prompt


    def info(self):

        return {

            "name": self.name,

            "type": self.type,

            "model": self.model,

            "temperature": self.temperature

        }