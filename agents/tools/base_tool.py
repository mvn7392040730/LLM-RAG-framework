from abc import ABC, abstractmethod


class BaseTool(ABC):
    name = ""

    @abstractmethod
    def run(self, query: str):
        pass