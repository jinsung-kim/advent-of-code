file_path = "input_files/day01.txt"

from collections import Counter

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def part_one(puzzle_input):
    freq = Counter(map(int, puzzle_input))
    common = [k for k, _ in freq.most_common(3)]
    return common[0] * common[1] * common[2]


def part_two(puzzle_input):
    freq = Counter(map(int, puzzle_input))
    common = [k for k, _ in freq.most_common()[-3:]]
    return common[0] * common[1] * common[2]


# https://adventofcode.com/2026/day/1
def main():
    print(part_one(day_puzzle_input))  # 228101132
    print(part_two(day_puzzle_input))  # 82294380


if __name__ == "__main__":
    main()
