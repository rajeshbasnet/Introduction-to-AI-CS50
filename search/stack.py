from node import Node

class Stack:
    frontier: list[Node]

    def __init__(self):
        self.frontier: list[Node] = []

    def add(self, node):
        self.frontier.append(node)

    def remove(self):
        if self.empty():
            raise Exception("Empty Stack")
        self.frontier = self.frontier[:-1]

    def empty(self):
        return len(self.frontier) == 0

    def contains_state(self, state):
        return any([node for node in self.frontier if node.state == state])
