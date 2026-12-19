class Node:
    state: tuple[int, int]
    parent: Node | None
    action: str | None
    cost: int = 0

    def __init__(self, state, parent: Node | None = None,
                 action: str | None = None, cost: int = 0):
        self.state = state
        self.parent = parent
        self.action = action
        self.cost = cost
