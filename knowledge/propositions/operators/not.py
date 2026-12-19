from knowledge.propositions.symbol import Symbol
from knowledge.propositions.sentence import Sentence


class Not(Sentence):
    def __init__(self, operand: Sentence):
        self.operand = operand

    def evaluate(self, model: dict[str, bool]):
        return not self.operand.evaluate(model)

    def symbols(self) -> set[str]:
        return self.operand.symbols()

    def formula(self) -> str:
        return f"¬({self.operand.formula()})"
