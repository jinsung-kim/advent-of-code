file_path = "input_files/day04.txt"

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def shortest(code):
    n = len(code)
    for L in range(1, n + 1):
        valid = True
        for offset in range(L):
            barcode = code[offset::L]
            colors_in = {c for c in barcode if c != "?"}

            if len(colors_in) > 1:
                valid = False
                break

        if valid:
            return L

    return n


def part_one(puzzle_input):
    return sum([shortest(c) for c in puzzle_input])


def part_two(puzzle_input):
    return shortest("".join(puzzle_input))


# https://adventofcode.com/2026/day/4
def main():
    print(part_one(day_puzzle_input))  # 8039
    print(part_two(day_puzzle_input))  # 1765


if __name__ == "__main__":
    main()
