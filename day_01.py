from collections import Counter
from math import prod


def part1(x):
    c = Counter(x.splitlines()).most_common()
    return prod(int(n) for n, _ in c[:3]), c


def part2(_, shared):
    return prod(int(n) for n, _ in shared[-3:])
