from pathlib import Path

from node import Node
from stack import Stack


class Maze:
    def __init__(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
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

    def neighbours(self, state: tuple[int, int]) -> list[tuple[int, int]]:
        (row, column) = state

        action_candidates = [
            ("up", (row - 1, column)),
            ("down", (row + 1, column)),
            ("left", (row, column - 1)),
            ("right", (row, column + 1))
        ]

        candidates = []
        for action, (r, c) in action_candidates:
            if ((0 <= r < self.height) and (0 <= c < self.width)) and not self.walls[r][c]:
                candidates.append((action, (r, c)))
        return candidates

    def solve(self):
        node = Node(state=self.start, parent=None, actions=None)
        frontier = Stack()
        frontier.add(node)
        print(f"Added first start node.....{node.state}")

        for r in range(100):
            print("====================")
            if frontier.empty():
                print(f"Frontier empty at index: {r}")
                break

            pop_node = frontier.remove()
            print(f"Removed node {pop_node.state}")

            if pop_node.state == maze.goal:
                print("Goal")
                break
            else:
                self.explored.append(pop_node.state)
                print(f"Added state: {pop_node.state} to explored state")
                neighbours = self.neighbours(pop_node.state)

                for neighbour in neighbours:
                    action, state = neighbour
                    if state in self.explored:
                        print(f"Explored state: {state}")
                        continue

                    frontier.add(Node(state, parent=pop_node, actions=[action]))
                    print(f"Added neighbours: Action {action}. State: {state}")

    def display(self):
        for state in self.explored:
            (i, j) = state
            self.walls[i][j] = "X"

    def grid_to_txt(self, filename: str, start: tuple[int, int] | None, goal: tuple[int, int] | None):
        symbols = {True: "#", False: " ", "X": "-"}  # wall, open, explored
        lines = []
        for i, row in enumerate(self.walls):
            line = ""
            for j, cell in enumerate(row):
                if (i, j) == start:
                    line += "A"
                elif (i, j) == goal:
                    line += "B"
                else:
                    line += symbols[cell]
            lines.append(line)

        with open(filename, "w") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    parent = Path(__file__).resolve().parent
    maze_txt = parent / "greedy_win_maze.txt"
    output_text = parent / "explored.txt"
    maze = Maze(maze_txt)
    # print(maze.height, maze.width)
    maze.solve()
    maze.display()
    print(f"Total explored steps: {len(maze.explored)} \n{maze.explored}")
    maze.grid_to_txt(str(output_text), start=(1, 1), goal=(13, 13))
    # print(f"\nExplored states: {maze.explored}")
