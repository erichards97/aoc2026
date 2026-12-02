WAYPOINTS = "roygbv"
WAYPOINT_IDX = {w: i for i, w in enumerate(WAYPOINTS)}


# Could cache this - puzzle input isn't large enough for this to be beneficial
def compare(i, j):
    if i == j:
        return len(WAYPOINTS)
    else:
        i = WAYPOINT_IDX[i]
        j = WAYPOINT_IDX[j]
        if i < j:
            return j - i
        else:
            return len(WAYPOINTS) + j - i


def part1(x):
    y = "r" + x
    result = sum(compare(y[i], y[i + 1]) for i in range(len(y) - 1))
    return result, None


def part2(x, _):
    y = "r" + x
    y = sorted(y, key=lambda z: WAYPOINT_IDX[z], reverse=True)
    return sum(compare(y[i], y[i + 1]) for i in range(len(y) - 1))
