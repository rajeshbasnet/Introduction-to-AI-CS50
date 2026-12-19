from .sentence import Sentence


class Symbol(Sentence):
    def __init__(self, name: str):
        self.name = name

    def evaluate(self, model: dict[str, bool]):
        return model[self.name]

    def symbols(self) -> set[str]:
        return set(self.name)

    def formula(self) -> str:
        return f"{self.name}"
