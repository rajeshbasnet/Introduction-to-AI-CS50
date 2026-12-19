from pathlib import Path

from node import Node
from queue_frontier import QueueFrontier


class Maze:
    start: tuple[int, int]
    goal: tuple[int, int]
    height: int
    width: int
    explored: list[tuple[int, int]]
    walls: list[list]

    def __init__(self, path: Path):
        self.walls = []
        self.explored = []

        with path.open("r", encoding="utf-8") as maze_file:
            contents = maze_file.read()
            contents = contents.splitlines()

        self.height = len(contents)
        self.width = max([len(content) for content in contents])

        if not contents:
            raise Exception("Empty content")

        for i in range(self.height):
            row = []
            for j in range(self.width):
                if contents[i][j] == "#":
                    row.append(True)
                elif contents[i][j] == "A":
                    self.start = (i, j)
                    row.append(False)
                elif contents[i][j] == "B":
                    self.goal = (i, j)
                    row.append(False)
                else:
                    row.append(False)
            self.walls.append(row)

    def _neighbors(self, state) -> list[tuple[str, tuple[int, int]]]:
        (row, col) = state
        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1))
        ]

        selected_candidates: list[tuple[str, tuple[int, int]]] = []
        for (action, state) in candidates:
            (r, c) = state
            if (0 <= r < self.height and 0 <= c < self.width) and not self.walls[r][c]:
                selected_candidates.append((action, state))
        return selected_candidates

    def solve_maze(self, _maze: Maze):
        start_node = Node(state=maze.start, parent=None, actions=None)
        queue = QueueFrontier()
        queue.add(start_node)
        print("Starting maze.......")

        for index in range(100):
            node = queue.remove()
            self.explored.append(node.state)
            print(f"\nAction: {node.actions} {node.state}.")

            if node.state == self.goal:
                print("Goal")
                break

            # Find possible neighbors
            neighbors = self._neighbors(node.state)
            for (action, state) in neighbors:
                if state in self.explored:
                    print(f"Skipping possible neighbor due to explored state: {state}")
                    continue
                queue.add(Node(state=state, parent=node, actions=action))


if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "greedy_win_maze.txt"
    maze = Maze(path)
    maze.solve_maze(maze)
    print(f"Total explored steps: {len(maze.explored)} \n{maze.explored}")
