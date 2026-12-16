class Node:
    state: tuple[int, int]
    parent: Node | None
    action: str | None

    def __init__(self, state, parent: Node | None = None, action: str | None = None):
        self.state = state
        self.parent = parent
        self.action = action
