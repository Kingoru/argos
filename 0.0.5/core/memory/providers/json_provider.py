import json
import os

from core.memory.provider import MemoryProvider


class JsonProvider(MemoryProvider):

    def __init__(self):

        self.base_path = "storage/memory"

        os.makedirs(
            self.base_path,
            exist_ok=True
        )

        self.profile_file = os.path.join(
            self.base_path,
            "profile.json"
        )

        self.preferences_file = os.path.join(
            self.base_path,
            "preferences.json"
        )

        self.facts_file = os.path.join(
            self.base_path,
            "facts.json"
        )

        self.episodes_file = os.path.join(
            self.base_path,
            "episodes.json"
        )

        self.load()



    def load(self):

        self.profile = self._load_json(
            self.profile_file,
            {}
        )

        self.preferences = self._load_json(
            self.preferences_file,
            {}
        )

        self.facts = self._load_json(
            self.facts_file,
            []
        )

        self.episodes = self._load_json(
            self.episodes_file,
            []
        )



    def save(self):

        self._save_json(
            self.profile_file,
            self.profile
        )

        self._save_json(
            self.preferences_file,
            self.preferences
        )

        self._save_json(
            self.facts_file,
            self.facts
        )

        self._save_json(
            self.episodes_file,
            self.episodes
        )



    def add_fact(
        self,
        fact
    ):

        self.facts.append(
            fact
        )

        self.save()



    def get_facts(self):

        return self.facts



    def _load_json(
        self,
        file,
        default
    ):

        if not os.path.exists(file):

            return default

        with open(
            file,
            "r",
            encoding="utf8"
        ) as f:

            return json.load(f)



    def _save_json(
        self,
        file,
        data
    ):

        with open(
            file,
            "w",
            encoding="utf8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )