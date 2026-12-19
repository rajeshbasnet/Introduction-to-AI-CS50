from node import Node

class Stack:
    frontier: list[Node]

    def __init__(self):
        self.frontier: list[Node] = []

    def add(self, node):
        self.frontier.append(node)

    def remove(self) -> Node:
        if self.empty():
            raise Exception("Empty Stack")
        return self.frontier.pop()

    def empty(self):
        return len(self.frontier) == 0

    def contains_state(self, state):
        return any([node for node in self.frontier if node.state == state])
