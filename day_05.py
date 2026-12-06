import operator
from functools import partial


def backspace(x):
    x = str(x)
    if len(x) == 1:
        return 0
    return int(x[: len(x) - 1])


def replace(num, before, after):
    return int(str(num).replace(before, after))


def octal(x):
    return int(oct(x)[2:])


def append_digit(num, digit):
    return int(str(num) + digit)


def part1(puzzle):
    buttons = puzzle.split("[")
    operations = []
    for button in buttons:
        button = list(button.strip().removesuffix("]"))
        if not len(button):
            continue
        match button:
            case ["*", x]:
                operations.append(partial(operator.mul, int(x)))
            case ["/", x]:
                operations.append(partial(lambda a, b: b // a, int(x)))
            case ["b", "k", "s", "p"]:
                operations.append(backspace)
            case [x, "-", ">", y]:
                operations.append(partial(replace, before=x, after=y))
            case ["o", "c", "t"]:
                operations.append(octal)
            case [x] if x.isdigit():
                operations.append(partial(append_digit, digit=x))
            case _:
                raise ValueError(f"Unrecognised button: {button}")

    combos = []
    for i, op1 in enumerate(operations):
        for j, op2 in enumerate(operations):
            for k, op3 in enumerate(operations):
                combos.append([op1, op2, op3])

    results = set()
    for combo in combos:
        n = 0
        for op in combo:
            n = op(n)
        results.add(n)

    return sum(results), operations


def wrapper(num, operation):
    result = operation(num)
    if result > 9999:
        return num
    return result


def part2(_, operations):
    stack = [(0, op) for op in operations]
    nums = set()
    while stack:
        num, operation = stack.pop()
        result = wrapper(num, operation)

        if result not in nums:
            nums.add(result)
            for new_op in operations:
                stack.append((result, new_op))

    return sum(nums)
