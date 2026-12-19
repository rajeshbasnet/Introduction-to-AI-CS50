class Node:
    state: tuple[int, int]
    parent: tuple[int, int] | None
    actions: str | None

    def __init__(self, state: tuple[int, int],
                 parent: tuple[int, int] | None, actions: str | None):
        self.state = state
        self.parent = parent
        self.actions = actions
