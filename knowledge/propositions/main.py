from .operators import And, Or, Not, Sentence, Symbol, Implication

# Logical sentences
# P = It's raining
# Q = Harry visited Hagrid
# R = Harry visited Dumbledore

P = Symbol("P")
Q = Symbol("Q")
R = Symbol("R")

# Possible models in the world = 2^3 = 8
possible_models = [
    {'P': True, 'Q': True, 'R': True},
    {'P': True, 'Q': True, 'R': False},
    {'P': True, 'Q': False, 'R': True},
    {'P': True, 'Q': False, 'R': False},
    {'P': False, 'Q': True, 'R': True},
    {'P': False, 'Q': True, 'R': False},
    {'P': False, 'Q': False, 'R': True},
    {'P': False, 'Q': False, 'R': False}
]

# Knowledge base
knowledge_base = And(
    Implication(Not(P), Q),
    Or(Q, R),
    Not(And(Q, R)),
    R
)

# Model checking
def model_check(knowledge: Sentence, query: Sentence):
    for model in possible_models:
        kb_eval = knowledge_base.evaluate(model)
        # We don't care about anything that returns false on knowledge base
        # We only care when knowledge base is true so we check against query
        if kb_eval:
            query_eval = query.evaluate(model)
            # If knowledge base is true and query is true then
            # Knowledge base entails query
            if not query_eval:
                return False
    return True

if __name__ == "__main__":
    result = model_check(knowledge_base, P)
    print(result)

