class PriorityQueueFrontier:
    def __init__(self):
        self.frontier: list[tuple[int, tuple[int, int]]] = []

    def add(self, priority, state):
        self.frontier.append((priority, state))

    def remove(self) -> tuple[int, int]:
        if self.empty():
            raise Exception("Frontier empty")

        _priority = self.frontier[0][0]
        _index = 0
        for index, (priority, state) in enumerate(self.frontier, start=0):
            if priority < _priority:
                _priority = priority
                _index = index
        (priority, state) = self.frontier.pop(index)
        return state

    def empty(self):
        return len(self.frontier) == 0
