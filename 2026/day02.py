file_path = "input_files/day02.txt"

from collections import Counter

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def part_one(puzzle_input):
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    path = 0
    curr = pos["r"]

    for ch in puzzle_input[0]:
        target = pos[ch]
        steps = target - curr

        if steps <= 0:
            path += 6
        path += steps
        curr = target

    return path


def part_two(puzzle_input):
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    counts = Counter("".join(puzzle_input[0]))

    path = 0
    curr = pos["r"]

    for ch in ["r", "v", "b", "g", "y", "o"]:
        for _ in range(counts[ch]):
            target = pos[ch]
            steps = target - curr
            if steps <= 0:
                steps += 6
            path += steps
            curr = target

    return path


# https://adventofcode.com/2026/day/2
def main():
    print(part_one(day_puzzle_input))  # 3559
    print(part_two(day_puzzle_input))  # 5833


if __name__ == "__main__":
    main()
