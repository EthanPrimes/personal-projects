with open("advent-of-code/data/03-input.txt", "r") as file:
    grid = file.readlines()

grid = [row.strip() for row in grid]

# grid = """#...#
# .....
# .....
# .....
# #...#""".split()

X, Y = len(grid[0]), len(grid)

def elt_squares(i, j):
    # Determines how many squares have i, j as the top left corner
    total = 0
    for k in range(j+1, X):
        if grid[i][k] == "#":
            diff = k - j
            if i+diff < Y:
                total += (
                    (grid[i+diff][j] == "#")
                    and (grid[i+diff][k] == "#")
                )

    return total

# Part 1
total_squares = 0
for i, row in enumerate(grid):
    for j, elt in enumerate(row):
        if elt == "#":
            total_squares += elt_squares(i, j)


print(total_squares)

# Part 2
"""
Here's how we can solve this: instead of scanning the rest of the row for other squares, scan the box below or to the right of the current square. For each tree in that range, test if the result forms a square.
"""
# grid = """#######
# #######
# #######
# #######
# #######
# #######
# #######""".split()
X, Y = len(grid[0]), len(grid)

def rotated_squares(i, j):
    # Determines how many rotated squares have i, j as the top left corner
        total = 0
        for l in range(i, Y):
            for k in range(j+1, X):
                if grid[l][k] == "#":
                    xd = k - j
                    yd = l - i
                    if (0 <= j+xd-yd < X) and (0 <= i+yd+xd < Y) and (0 <= j-yd < X) and (0 <= i+xd < Y):
                        total += (
                            (grid[i+yd+xd][j+xd-yd] == "#")
                            and (grid[i+xd][j-yd] == "#")
                        )

        return total

total_squares = 0
for i, row in enumerate(grid):
    for j, elt in enumerate(row):
        if elt == "#":
            total_squares += rotated_squares(i, j)


print(total_squares)
