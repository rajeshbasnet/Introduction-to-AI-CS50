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
        self.explored = set()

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

    def _neighbours(self, state: tuple[int, int]) -> list[tuple[str, tuple[int, int]]]:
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
                candidates.append((action, (r, c)))
        return candidates

    def heuristic_fn(self, state: tuple[int, int]):
        (x1, y1) = state
        (x2, y2) = self.goal
        return abs(x2 - x1) + abs(y2 - y1)

    def solve_maze_with_astar(self):
        node = Node(state=self.start, parent=None, action=None, cost=0)
        frontier = PriorityQueueFrontier()
        frontier.add(0, node)
        print(f"Added first start node: {node.state} with priority:0")

        for r in range(100):
            print("====================")
            if frontier.empty():
                print(f"Frontier empty at index: {r}")
                break

            _node = frontier.remove()

            # If P1 -> X and P2 -> X then,
            # Explored {P1} - Pop P1 finds X - {X, P2}
            # Explored {P1, P2} - Pop P2 finds X - {X, X}s
            # We do over X finds other neighbors Y
            # Explored {P1, P2, X} Queue - {X(because we had 2 X), Y}
            # Since X is already explored we go to Y
            if _node.state in self.explored:
                print(f"Skipping explored state: {_node.state}")
                continue

            print(f"Removed node {_node.state}")

            if _node.state == self.goal:
                print("Goal")
                break
            else:
                self.explored.add(_node.state)
                print(f"Added state: {_node.state} to explored state")
                neighbours = self._neighbours(_node.state)

                for neighbour in neighbours:
                    (action, state) = neighbour
                    if state in self.explored:
                        print(f"Skipping explored state: {state}")
                        continue

                    g = _node.cost + 1
                    h = self.heuristic_fn(state)
                    priority = g + h
                    print(f"Possible neighbour: Priority: {g + h} Action {action}. State: {state}. Cost: {g}")
                    frontier.add(priority, Node(state, parent=_node, action=action, cost=g))

    def solve_maze_with_greedy(self):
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

            # If P1 -> X and P2 -> X then,
            # Explored {P1} - Pop P1 finds X - {X, P2}
            # Explored {P1, P2} - Pop P2 finds X - {X, X}s
            # We do over X finds other neighbors Y
            # Explored {P1, P2, X} Queue - {X(because we had 2 X), Y}
            # Since X is already explored we go to Y
            if _node.state in self.explored:
                print(f"Skipping explored state: {_node.state}")
                continue

            print(f"Removed node {_node.state}")

            if _node.state == self.goal:
                print("Goal")
                break
            else:
                self.explored.add(_node.state)
                print(f"Added state: {_node.state} to explored state")
                neighbours = self._neighbours(_node.state)

                for neighbour in neighbours:
                    (action, state) = neighbour
                    if state in self.explored:
                        print(f"Skipping explored state: {state}")
                        continue

                    h = self.heuristic_fn(state)
                    priority = h
                    print(f"Possible neighbor: Priority: {h} Action {action}. State: {state}")
                    frontier.add(priority, Node(state, parent=_node, action=action))


if __name__ == "__main__":
    parent = Path(__file__).resolve().parent
    maze_txt = parent / "greedy_win_maze.txt"

    maze = Maze(maze_txt)
    maze.solve_maze_with_greedy()
    print(f"Total steps Greedy: {len(maze.explored)}")

    maze = Maze(maze_txt)
    maze.solve_maze_with_astar()
    print(f"Total steps A*: {len(maze.explored)}")
