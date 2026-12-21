from .sentence import Sentence
from .symbol import Symbol


class Implication(Sentence):

    def __init__(self, *operands: Sentence):
        self.operands = operands

    def evaluate(self, model: dict[str, bool]):
        eval_ = [operand.evaluate(model) for operand in self.operands]
        return not eval_[0] or eval_[1]

    def formula(self) -> str:
        return ("(" + " -> "
                .join([operand.formula()
                       for operand in self.operands])
                + ")")

    def symbols(self) -> set[str]:
        return (set().union(
            *(operand.symbols()
              for operand in self.operands)))


