import numpy as np
import matplotlib.pyplot as plt

from cellularAutomata.langton.langtonLoopConfig import *
# TODO: Add generation number

class LangtonLoop:
    def __init__(self, grid_size=200):
        self.grid_size = grid_size
        self.grid = np.zeros((grid_size, grid_size), dtype=int)
        self._load_initial_pattern()

    def _load_initial_pattern(self) -> None:
        pattern = []
        for string_pattern in INIT_PATTERN:
            row = [int(char) for char in string_pattern]
            pattern.append(row)
        pattern = np.array(pattern)

        start_x = (self.grid_size - pattern.shape[0]) // 2
        start_y = (self.grid_size - pattern.shape[1]) // 2
        for i in range(pattern.shape[0]):
            for j in range(pattern.shape[1]):
                self.grid[start_x + i, start_y + j] = pattern[i, j]

    def _new_value(self, i, j, grid)-> int:
        """
            Determine which rule to apply based on the neighborhood.
            Since the rules are rotation invariant, we check all 4 rotations.
        """
        directions = 4
        neighbors = self._get_neighborhood(i, j, grid)[1:]
        center = grid[i, j]
        for r in range(directions):
            key = f"{center}" + "".join(str(neighbors[(r + d) % directions]) for d in range(directions))
            if key in RULES:
                return int(RULES[key])
        return grid[i, j]


    def step(self) -> np.ndarray:
        new_grid = np.zeros((self.grid_size, self.grid_size), dtype=int)
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                new_grid[i, j] = self._new_value(i, j, self.grid)
        self.grid = new_grid
        return self.grid

    def _get_neighborhood(self, x, y, grid) -> list:
        north = grid[(x - 1) % self.grid_size, y]
        south = grid[(x + 1) % self.grid_size, y]
        east = grid[x, (y + 1) % self.grid_size]
        west = grid[x, (y - 1) % self.grid_size]
        center = grid[x, y]
        return [center, north, east, south, west] # Follow the CNESW RULE order

if __name__ == "__main__":
    langton_loop = LangtonLoop(grid_size=70)
    steps = 151
    for step in range(steps):
        langton_loop.step()
        plt.imshow(langton_loop.grid, cmap='viridis', interpolation='nearest')
        plt.title(f"Langton's Loop - Step {step}")
        plt.pause(0.2)
    plt.show()
