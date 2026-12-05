from collections import defaultdict


# In hindsight the two-pointer approach would have been simpler for part1,
# but keeping this implementation as an interesting alternative
def part1(puzzle):
    forest = puzzle.splitlines()
    trees_by_x = defaultdict(list)
    trees_by_y = defaultdict(list)
    for i, row in enumerate(forest):
        for j, cell in enumerate(row):
            if cell == "#":
                trees_by_x[j].append(i)
                trees_by_y[i].append(j)

    squares = 0
    for y, xs in trees_by_y.items():  # row-by-row
        for x in xs:
            for x2 in xs:  # consider each tree with any further along the same row
                if x < x2:
                    # we have (x, y) and (x2, y)
                    # we need to see if (x, y2) and (x2, y2) exist
                    y2 = y + x2 - x
                    if (y2 in trees_by_x[x]) and (y2 in trees_by_x[x2]):
                        squares += 1
    return squares, (trees_by_x, trees_by_y)


def check_grid(grid, i, j):
    if 0 <= i < len(grid):
        if 0 <= j < len(grid[i]):
            return grid[i][j] == "#"
    return False


def part2(puzzle, _):
    forest = puzzle.splitlines()
    squares = 0
    for a_i in range(len(forest)):
        for a_j in range(len(forest[a_i])):
            # Found our first tree
            if forest[a_i][a_j] == "#":
                # Only look for second trees on the same row or below tree a, and to the right
                # i.e. bottom-right quadrant of the map relative to a
                for b_i in range(a_i, len(forest)):
                    for b_j in range(a_j + 1, len(forest[b_i])):
                        # Found our second tree
                        if forest[b_i][b_j] == "#":
                            i_diff = b_i - a_i
                            j_diff = b_j - a_j
                            # See if the other two corners exist
                            # Only check the lower-left side of a -> b to avoid double-counting
                            c = (a_i + j_diff, a_j - i_diff)
                            d = (b_i + j_diff, b_j - i_diff)
                            if check_grid(forest, c[0], c[1]) and check_grid(forest, d[0], d[1]):
                                squares += 1  # Match
    return squares
