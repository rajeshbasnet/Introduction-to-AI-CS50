from knowledge.propositions.symbol import Symbol
from knowledge.propositions.sentence import Sentence


class And(Sentence):
    def __init__(self, *operands: Sentence):
        self.operands = operands

    def evaluate(self, model: dict[str, bool]):
        return all(operand.evaluate(model) for operand in self.operands)

    def symbols(self) -> set[str]:
        return set().union(*(operand.symbols() for operand in self.operands))

    def formula(self) -> str:
        return ("(" +  " ^ "
                .join(operand.formula()
                      for operand in self.operands)) + ")"


# if __name__ == "__main__":
#     _and = And(Symbol("P"), Symbol("Q"))
#     # print(_and.evaluate({"P": True, "Q": True}))