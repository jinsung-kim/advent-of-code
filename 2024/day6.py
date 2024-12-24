file_path = 'input_files/day6.txt'

with open(file_path, 'r') as file:
	day6_puzzle_input = file.read()


def parse_grid(puzzle_input):
	grid = puzzle_input.strip().split('\n')
	return [list(line) for line in grid]


def part_one(puzzle_input) -> int:
	grid = parse_grid(puzzle_input)

	map_pos = {}
	curr_pos = (-1, -1)
	orientation = 0  # 0: up, 1: right, 2: down, 3: left

	assert len(grid[0]) != 0

	for i in range(len(grid)):
		for j in range(len(grid[0])):
			pass

	assert curr_pos != (-1, -1)

	return len(map_pos)


def part_two(puzzle_input) -> int:
	pass


# https://adventofcode.com/2024/day/6
def main():
	print('Part One:', part_one(day6_puzzle_input))  # N/A
	print('Part Two:', part_two(day6_puzzle_input))  # N/A


if __name__ == '__main__':
	main()
