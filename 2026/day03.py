file_path = "input_files/day03.txt"

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def part_one(puzzle_input):
    sq = 0
    g = [list(c) for c in puzzle_input]
    depth = len(g)

    for ind in range(depth):
        row = g[ind]
        for i in range(depth):
            ch = row[i]
            if ch == "#":
                for j in range(i + 1, len(row)):
                    p = row[j]
                    if p == ch:
                        l = j - i
                        if (
                            ind + l < depth
                            and g[ind + l][i] == "#"
                            and g[ind + l][j] == "#"
                        ):
                            sq += 1

    return sq


def part_two(puzzle_input):
    sq = 0
    g = [list(c) for c in puzzle_input]

    hs = set()

    for i in range(len(g)):
        for j in range(len(g[0])):
            if g[i][j] == "#":
                hs.add((i, j))

    for i1, j1 in hs:
        for i2, j2 in hs:
            if i1 == i2 and j1 == j2:
                continue
            di, dj = i2 - i1, j2 - j1
            p3 = (i1 + dj, j1 - di)
            p4 = (i2 + dj, j2 - di)

            if p3 in hs and p4 in hs:
                sq += 1

    return sq // 4  # since we are counting each square 4 times.


# https://adventofcode.com/2026/day/3
def main():
    print(part_one(day_puzzle_input))  # 408
    print(part_two(day_puzzle_input))  # 2529


if __name__ == "__main__":
    main()
