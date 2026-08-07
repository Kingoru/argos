from abc import ABC, abstractmethod


class MemoryProvider(ABC):

    @abstractmethod
    def load(self):
        pass


    @abstractmethod
    def save(self):
        pass


    @abstractmethod
    def add_fact(self, fact):
        pass


    @abstractmethod
    def get_facts(self):
        pass