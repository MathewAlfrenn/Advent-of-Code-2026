from pathlib import Path


def minimum_instructions(barcode):
    for size in range(1, len(barcode) + 1):
        pattern = {}
        valid = True

        for index, color in enumerate(barcode):
            if color == "?": #dont care about ?
                continue

            position = index % size #decides the position of the color in the pattern

            if position in pattern and pattern[position] != color: #pattern not big enough
                valid = False
                break

            pattern[position] = color

        if valid:
            return size


barcodes = Path(__file__).with_name("input.txt").read_text().splitlines()

total = 0
for barcode in barcodes:
    total += minimum_instructions(barcode)

print(total)