import re

file_name = 'input_files/day03.txt'

with open(file_name, 'r') as file:
	day3_puzzle_input = file.read()


def part_one(puzzle_input):
	instructions = re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", puzzle_input)
	return sum([int(x) * int(y) for x, y in instructions])


def part_two(puzzle_input):
	conditional_mult_sum = 0
	matches = re.findall(r"(do\(\)|don\'t\(\)|mul\(\d{1,3},\d{1,3}\))", puzzle_input)

	enabled = True
	for match in matches:
		if match == 'do()':
			enabled = True
		elif match == "don't()":
			enabled = False
		elif enabled:
			conditional_mult_sum += part_one(match)

	return conditional_mult_sum


# https://adventofcode.com/2024/day/3
def main():
	print('Part One:', part_one(day3_puzzle_input))  # 163931492
	print('Part Two:', part_two(day3_puzzle_input))  # 76911921


if __name__ == '__main__':
	main()
