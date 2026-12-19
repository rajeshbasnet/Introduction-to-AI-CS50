from knowledge.propositions.symbol import Symbol
from knowledge.propositions.sentence import Sentence


class Or(Sentence):
    def __init__(self, *operands: Sentence):
        self.operands = operands

    def evaluate(self, model: dict[str, bool]):
        return (any(
            operand.evaluate(model)
            for operand in self.operands
        ))

    def symbols(self) -> set[str]:
        return (set().union(*(
            operand.symbols()
            for operand in self.operands
        )))

    def formula(self) -> str:
        return ("(" + " v "
                .join(operand.formula() for operand in self.operands)
                + ")")


if __name__ == "__main__":
    _and = Or(Symbol("P"), Symbol("Q"))
    print(_and.evaluate({"P": False, "Q": False}))