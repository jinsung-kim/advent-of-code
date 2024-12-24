file_path = 'input_files/day6.txt'

with open(file_path, 'r') as file:
	day6_puzzle_input = file.read()

options = {"^": (">", (-1, 0)), ">": ("v", (0, 1)), "v": ("<", (1, 0)), "<": ("^", (0, -1))}


def in_bounds(grid, i, j) -> bool:
	return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def parse_grid(puzzle_input):
	grid = puzzle_input.strip().split('\n')
	return [list(line) for line in grid]


def part_one(puzzle_input) -> int:
	grid = parse_grid(puzzle_input)

	map_pos = set()
	curr_pos = (-1, -1)
	orientation = None

	assert len(grid[0]) != 0

	for i in range(len(grid)):
		for j in range(len(grid[0])):
			if grid[i][j] in options:
				orientation = grid[i][j]
				curr_pos = (i, j)
				map_pos.add((i, j))
				break

	assert curr_pos != (-1, -1)
	assert orientation is not None

	while in_bounds(grid, curr_pos[0], curr_pos[1]):
		delta = options[orientation][1]
		ni, nj = curr_pos[0] + delta[0], curr_pos[1] + delta[1]

		if not in_bounds(grid, ni, nj):
			break

		if grid[ni][nj] == '#':
			orientation = options[orientation][0]
		else:
			map_pos.add((ni, nj))
			curr_pos = (ni, nj)

	return len(map_pos)


def part_two(puzzle_input) -> int:
	pass


# https://adventofcode.com/2024/day/6
def main():
	print('Part One:', part_one(day6_puzzle_input))  # 4778
	print('Part Two:', part_two(day6_puzzle_input))  # N/A


if __name__ == '__main__':
	main()
