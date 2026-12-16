from pathlib import Path

from node import Node
from priority_queue_frontier import PriorityQueueFrontier


class Maze:
    def __init__(self, path: Path):
        with open(path, "r", encoding="utf-8") as f:
            contents = f.read()
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max([len(item) for item in contents])
        self.explored = []

        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    if contents[i][j] == "A":
                        self.start = (i, j)
                        row.append(False)
                    elif contents[i][j] == "B":
                        self.goal = (i, j)
                        row.append(False)
                    elif contents[i][j] == " ":
                        row.append(False)
                    else:
                        row.append(True)
                except IndexError as e:
                    row.append(True)
            self.walls.append(row)

    def _neighbours(self, state: tuple[int, int]) -> list[tuple[int, tuple[str, tuple[int, int]]]]:
        (row, column) = state
        _candidates = [
            ("up", (row - 1, column)),
            ("down", (row + 1, column)),
            ("left", (row, column - 1)),
            ("right", (row, column + 1))
        ]

        candidates = []
        for action, (r, c) in _candidates:
            if (((0 <= r < self.height) and (0 <= c < self.width))
                    and not self.walls[r][c]):
                priority = self.heuristic_fn((r, c))
                candidates.append((priority, (action, (r, c))))
        return candidates

    def heuristic_fn(self, state: tuple[int, int]):
        (x1, y1) = state
        (x2, y2) = self.goal
        return abs(x2 - x1) + abs(y2 - y1)

    def solve(self):
        node = Node(state=self.start, parent=None, action=None)
        frontier = PriorityQueueFrontier()
        frontier.add(0, node)
        print(f"Added first start node: {node.state} with priority:0")

        for r in range(100):
            print("====================")
            if frontier.empty():
                print(f"Frontier empty at index: {r}")
                break

            _node = frontier.remove()
            print(f"Removed node {_node.state}")

            if _node.state == maze.goal:
                print("Goal")
                break
            else:
                self.explored.append(_node.state)
                print(f"Added state: {_node.state} to explored state")
                neighbours = self._neighbours(_node.state)

                for neighbour in neighbours:
                    priority, (action, state) = neighbour
                    if state in self.explored:
                        print(f"Explored state: {state}")
                        continue

                    print(f"Possible neighbour: Priority: {priority} Action {action}. State: {state}")
                    frontier.add(priority, Node(state, parent=_node, action=action))


if __name__ == "__main__":
    parent = Path(__file__).resolve().parent
    maze_txt = parent / "maze.txt"
    output_text = parent / "explored.txt"
    maze = Maze(maze_txt)
    maze.solve()
    print(f"Total steps: {len(maze.explored)}")
