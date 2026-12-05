from math import ceil


def instruction_generates_barcode(instruction, barcode):
    instruction = list(instruction)  # so we can assign values to wildcards in the instruction
    step = len(instruction)
    # split the barcode into substrings matching instruction length
    parts = [barcode[i * step : (i + 1) * step] for i in range(ceil(len(barcode) / step))]

    for part in parts:
        for i, colour in enumerate(part):
            # bind wildcards to concrete values (to avoid wildcards matching multiple colours across different parts)
            if instruction[i] == "?":
                instruction[i] = colour
            if (colour != instruction[i]) and (colour != "?"):
                return False
    return True


def shortest_instruction_length(barcode):
    for i in range(1, len(barcode) + 1):  # start with single char, work up to the full barcode
        instruction = barcode[:i]
        if instruction_generates_barcode(instruction, barcode):
            return i
    return len(barcode)


def part1(barcodes):
    return sum(shortest_instruction_length(b) for b in barcodes.splitlines()), None


def part2(barcode, _):
    barcode = "".join(barcode.splitlines())
    return shortest_instruction_length(barcode)
