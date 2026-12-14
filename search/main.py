class Maze:
    def __init__(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            contents = f.read()
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max([len(item) for item in contents])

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
            if (r >= 0 and r < self.height) and (c >= 0 and c < self.width):
                candidates.append((action, (r, c)))
        return candidates


maze = Maze("maze.txt")
maze.neighbours((3, 0))
