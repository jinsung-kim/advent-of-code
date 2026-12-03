file_path = "input_files/day03.txt"

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def find_squares(puzzle_input, dc_zero):
    sq = 0
    g = [list(c) for c in puzzle_input]

    hs = set()

    for i in range(len(g)):
        for j in range(len(g[0])):
            if g[i][j] == "#":
                hs.add((i, j))

    for r1, c1 in hs:
        for r2, c2 in hs:
            if r1 == r2 and c1 == c2:
                continue
            dr, dc = r2 - r1, c2 - c1

            if dc_zero and dc != 0:
                continue
            p3 = (r1 + dc, c1 - dr)
            p4 = (r2 + dc, c2 - dr)

            if p3 in hs and p4 in hs:
                sq += 1

    # Checks how much are we overcounting by?
    if dc_zero:
        return sq // 2
    else:
        return sq // 4


def part_one(puzzle_input):
    return find_squares(puzzle_input, True)


def part_two(puzzle_input):
    return find_squares(puzzle_input, False)


# https://adventofcode.com/2026/day/3
def main():
    print(part_one(day_puzzle_input))  # 408
    print(part_two(day_puzzle_input))  # 2529


if __name__ == "__main__":
    main()
