## Example: python3 python_runner.py --day 1

import argparse
import importlib
from pathlib import Path
import time


def main():
    arg_parser = argparse.ArgumentParser("Advent of Code - Python Helper")
    arg_parser.add_argument("--day", required=True, type=str)

    args = arg_parser.parse_args()
    day_string = args.day.zfill(2)  # 1 -> 01
    day = importlib.import_module(f"day_{day_string}")  # day_01.py, day_02.py, etc

    expected = Path(f"expected/day_{day_string}.txt").read_text().splitlines()
    if len(expected) != 2:
        raise ValueError("Expected 'expected.txt' to contain two lines, representing the expected values for parts 1 and 2")

    puzzle = Path(f"puzzles/day_{day_string}_1.txt").read_text()

    ### Part one
    start_time = time.perf_counter()
    result_one, shared = day.part1(puzzle)
    print(f"Part 1: {result_one} (Execution Time: {time.perf_counter() - start_time:.6f} seconds)")

    if str(result_one) != expected[0]:
        print(f"Part 1 result ({result_one}) does not match expected value ({expected[0]})!")

    ### Part two
    if (puzzle_two := Path(f"puzzles/day_{day_string}_2.txt")).exists():  # Re-use puzzle from part one if they're the same
        puzzle = puzzle_two.read_text()

    second_start_time = time.perf_counter()
    result_two = day.part2(puzzle, shared)

    if str(result_two) != expected[1]:
        print(f"Part 2 result ({result_two}) does not match expected value ({expected[1]})!")
    print(f"Part 2: {result_two} (Execution Time: {time.perf_counter() - second_start_time:.6f} seconds)")


if __name__ == "__main__":
    main()
