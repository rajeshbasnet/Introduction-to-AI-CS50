from node import Node


class QueueFrontier:
    frontier: list

    def __init__(self):
        self.frontier = []

    def add(self, node: Node):
        self.frontier.append(node)

    def remove(self):
        if self.empty():
            raise Exception("Queue is empty. Cannot remove node from queue")
        first_node = self.frontier[0]
        self.frontier = self.frontier[1:]
        return first_node

    def empty(self):
        return len(self.frontier) == 0
