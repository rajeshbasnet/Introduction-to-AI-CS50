from abc import ABC, abstractmethod


class Sentence(ABC):

    @abstractmethod
    def evaluate(self, model: dict[str, bool]):
        pass

    @abstractmethod
    def symbols(self) -> set[str]:
        pass

    @abstractmethod
    def formula(self) -> str:
        pass
