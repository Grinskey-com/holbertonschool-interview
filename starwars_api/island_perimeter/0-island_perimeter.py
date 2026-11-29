#!/usr/bin/python3
"""Island Perimeter Question"""


def island_perimeter(grid):
    """Return the perimeter of the island described in grid.

    grid is a list of lists of integers where 0 is water and 1 is land.
    Cells are connected horizontally/vertically only.
    """
    perimeter = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 1:
                # Each land cell starts with 4 sides
                perimeter += 4
                # Subtract 2 for each shared edge (counted once per pair)
                if i > 0 and grid[i - 1][j] == 1:
                    perimeter -= 2
                if j > 0 and grid[i][j - 1] == 1:
                    perimeter -= 2

    return perimeter
