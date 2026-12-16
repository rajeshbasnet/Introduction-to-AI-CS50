from node import Node


class PriorityQueueFrontier:
    """
    In Greedy Best First Search, we use Manhattan distance |x| + |y| as a
    heuristic function to solve a maze. This distance becomes our priority.

    While In A* Search, we use h(fn) + cost(steps taken so far) as a priority.
    """

    def __init__(self):
        self.frontier: list[tuple[int, Node]] = []

    def add(self, priority: int, node: Node):
        self.frontier.append((priority, node))

    def remove(self) -> Node:
        """
        If we have two node with same priority.Let's say B has two neighbors
        C = (2, (x1, y1)) and D = (2, (x2, y2)). When we remove node B from priority queue
        We find neighbors of B which is C and D we add them to priority queue with their priority
        we go to C first and see that's best priority and check if there is other node too.
        We see D and that's the best priority so we use D. (priority <= _priority) does this
        """
        if self.empty():
            raise Exception("Frontier empty")

        _priority = self.frontier[0][0]
        _index = 0
        for index, (priority, node) in enumerate(self.frontier, start=0):
            if priority <= _priority:
                _priority = priority
                _index = index
        (priority, node) = self.frontier.pop(_index)
        return node

    def empty(self):
        return len(self.frontier) == 0
