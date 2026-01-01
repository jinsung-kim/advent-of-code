import re

file_path = "input_files/day12.txt"

with open(file_path, 'r') as file:
	day_puzzle_input = file.read().split('\n\n')[-1].splitlines()

def part_one(puzzle_input):
	res = 0

	for line in puzzle_input:
		x, y, *counts = list(map(int, re.findall(r"\d+", line)))
		if x // 3 * y // 3 >= sum(counts):
			res += 1

	return res


# https://adventofcode.com/2025/day/12
def main():
	print(part_one(day_puzzle_input))  # 589


if __name__ == "__main__":
	main()
