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

        print("\n\n")

        for hospital in self.hospitals.copy():
            cost_from_current_location = self._cost(hospital)
            print(f"Current cost from hospital: {hospital} is {cost_from_current_location}")

            cost, local_minimum = self._find_local_minimum(hospital)

            if not (hospital == local_minimum) and local_minimum:
                print(f"Cost from local minimum for hospital: {hospital} is {local_minimum} at cost: {cost}")
                self.hospitals.remove(hospital)
                self.hospitals.add(local_minimum)

                self._update_cells(hospital, ' ')
                self._update_cells(local_minimum, '🏥')
            else:
                print(f"Cannot find possible candidates for hospital: {hospital}")

        for r in range(self.height):
            print(self.cells[r])

    def _find_local_minimum(self, state: tuple[int, int]) -> tuple[int, tuple[int, int]]:
        cost_from_current_location = self._cost(state)
        possible_neighbors = self._neighbors(state)
        possible_minima = self._possible__neighbors(cost_from_current_location, possible_neighbors)

        if possible_minima:
            return self._find_local_minimum(possible_minima)

        return cost_from_current_location, state

    def _cost(self, hospital):
        distance = 0
        for house in self.houses:
            distance = distance + Space._calculate_distance(hospital, house)

        return distance

    def _update_cells(self, state: tuple[int, int], value: str):
        r, c = state
        self.cells[r][c] = value

    def _possible__neighbors(self, current_cost_: int, neighbors: list[tuple[int, int]]) -> tuple[int, int] | None:
        min_cost = current_cost_
        best_candidate = None
        for neighbor in neighbors:
            cost_from_neighbor = self._cost(neighbor)
            if cost_from_neighbor < min_cost:
                min_cost = cost_from_neighbor
                best_candidate = neighbor
        return best_candidate

    @staticmethod
    def _calculate_distance(source, dest) -> int:
        (x1, y1) = source
        (x2, y2) = dest
        distance = abs(x1 - x2) + abs(y2 - y1)
        return distance

    def _neighbors(self, state: tuple[int, int]) -> list[tuple[int, int]]:
        (r, c) = state
        candidates = [
            ("up", (r - 1, c)),
            ("down", (r + 1, c)),
            ("left", (r, c - 1)),
            ("right", (r, c + 1))
        ]

        filtered_candidates: list[tuple[int, int]] = []
        for position, (row, col) in candidates:
            if ((0 <= row < self.height and 0 <= col < self.width) and
                    (row, col) not in self.houses and
                    (row, col) not in self.hospitals):
                filtered_candidates.append((row, col))

        return filtered_candidates


if __name__ == "__main__":
    hill = Space(10, 10)
    hill.create_space()
