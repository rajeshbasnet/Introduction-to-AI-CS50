class Space:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self.hospitals: list[tuple[int, int]] = []
        self.houses: list[tuple[int, int]] = []
        self.cells: list[list[tuple[int, int]]] = []
        self.candidates: list[tuple[int, int]] = []

    def create_space(self) -> None:
        for row in range(self.height):
            row_cells = []
            for col in range(self.width):
                row_cells.append((row, col))
                self.candidates.append((row, col))
            self.cells.append(row_cells)

    def generate_random_hospitals(self):
        pass


if __name__ == "__main__":
    hill = Space(10, 10)
    hill.create_space()
    print(hill.cells)
