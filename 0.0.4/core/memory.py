import json
from pathlib import Path


class Memory:


    def __init__(self):

        self.file = Path(
            "storage/memory.json"
        )

        self.data = {

            "profile": {},

            "facts": [],

            "preferences": []

        }

        self.load()



    def load(self):

        if self.file.exists():

            with open(
                self.file,
                "r",
                encoding="utf8"
            ) as f:

                self.data = json.load(f)



    def save(self):

        self.file.parent.mkdir(
            exist_ok=True
        )


        with open(
            self.file,
            "w",
            encoding="utf8"
        ) as f:

            json.dump(

                self.data,

                f,

                indent=4,

                ensure_ascii=False

            )



    def add_fact(
        self,
        fact
    ):

        self.data["facts"].append(
            fact
        )

        self.save()



    def set_profile(
        self,
        key,
        value
    ):

        self.data["profile"][key] = value

        self.save()



    def context(self):

        return json.dumps(
            self.data,
            ensure_ascii=False,
            indent=2
        )