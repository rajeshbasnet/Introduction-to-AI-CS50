from operators import And, Or, Not, Sentence, Symbol

if __name__ == "__main__":
    P = Symbol("P")
    Q = Symbol("Q")
    R = Symbol("R")

    model = {
        "P": True,
        "Q": False,
        "R": False
    }
    sentence: Sentence = And(P, Or(Q, Not(R)))
    print(sentence.formula())
