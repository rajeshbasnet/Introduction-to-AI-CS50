import random

import math


class Space:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self.hospitals: set[tuple[int, int]] = set()
        self.houses: set[tuple[int, int]] = set()
        self.cells: list[list[str]] = []
        self.candidates: set[tuple[int, int]] = set()

    def _available_spaces(self) -> set[tuple[int, int]]:
        for house in self.houses:
            if house in self.candidates:
                self.candidates.remove(house)
        for hospital in self.hospitals:
            if hospital in self.candidates:
                self.candidates.remove(hospital)
        return self.candidates

    def create_space(self) -> None:
        for row in range(self.height):
            row_cells = []
            for col in range(self.width):
                row_cells.append((row, col))
                self.candidates.add((row, col))
            self.cells.append(row_cells)

        # Generate random houses and hospital
        for i in range(3):
            (row, col) = random.choice(list(self._available_spaces()))
            self.hospitals.add((row, col))
        for j in range(10):
            (row, col) = random.choice(list(self._available_spaces()))
            self.houses.add((row, col))

        for r in range(self.height):
            for c in range(self.width):
                if (r, c) in self.houses:
                    self.cells[r][c] = '🏠'
                elif (r, c) in self.hospitals:
                    self.cells[r][c] = '🏥'
                else:
                    self.cells[r][c] = ' '

        for r in range(self.height):
            print(self.cells[r])

        for hospital in self.hospitals:
            for house in self.houses:
                distance_from_hospital = Space.__calculate_distance(hospital, house)
                possible_neighbors = self.__neighbors(hospital)
                possible_minima = Space.__possible_local_minima(distance_from_hospital, possible_neighbors, house)

                if isinstance(possible_minima, tuple):
                    self.__update_cells(hospital, ' ')
                    self.__update_cells(possible_minima, '🏥')
                else:
                    print(f"Cannot find possible candidates for hospital: {hospital}")

        for r in range(self.height):
            print(self.cells[r])

    def __update_cells(self, state: tuple[int, int], value: str):
        r, c = state
        self.cells[r][c] = value

    @staticmethod
    def __possible_local_minima(target, neighbors, dest) -> tuple[int, int] | None:
        possible_ = []
        for neighbor in neighbors:
            distance = Space.__calculate_distance(neighbor, dest)
            if distance < target:
                possible_.append(neighbor)
        return possible_[0] if len(possible_) > 0 else None

    @staticmethod
    def __calculate_distance(source, dest) -> int:
        (x1, y1) = source
        (x2, y2) = dest
        distance = abs(x1 - x2) + abs(y1 - y1)
        return distance

    def __neighbors(self, state: tuple[int, int]) -> list[tuple[int, int]]:
        (r, c) = state
        candidates = [
            ("up", (r + 1, c)),
            ("down", (r - 1, c)),
            ("left", (r, c - 1)),
            ("right", (r, c + 1))
        ]

        filtered_candidates: list[tuple[int, int]] = []
        for position, (row, col) in candidates:
            if (not (row >= self.height and col >= self.width) and
                    (row, col) not in self.houses or
                    (row, col) not in self.hospitals):
                filtered_candidates.append((row, col))

        return filtered_candidates


if __name__ == "__main__":
    hill = Space(10, 10)
    hill.create_space()
