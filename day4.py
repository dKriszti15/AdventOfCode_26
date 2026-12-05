def minimum_instructions(barcode):
    for period in range(1, len(barcode) + 1):
        instructions = [None] * period
        for index, color in enumerate(barcode):
            slot = index % period
            if color != "?" and instructions[slot] not in (None, color):
                break
            if color != "?":
                instructions[slot] = color
        else:
            return period

    return len(barcode)

with open("input1.txt") as f:
    barcode = "".join(line.strip() for line in f if line.strip())

print(minimum_instructions(barcode))
