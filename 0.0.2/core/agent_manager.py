import json
from pathlib import Path

from core.agent import Agent


class AgentManager:


    def __init__(self):

        self.agents = {}

        self.load_agents()



    def load_agents(self):

        folder = Path("agents")


        for file in folder.glob("*.json"):

            with open(
                file,
                "r",
                encoding="utf8"
            ) as f:

                data = json.load(f)


            agent = Agent(

                name=data["name"],

                agent_type=data["type"],

                model=data["model"],

                temperature=data["temperature"],

                system_prompt=data["system_prompt"]

            )


            self.agents[file.stem] = agent



    def get(self,name):

        return self.agents.get(name)



    def list(self):

        return self.agents