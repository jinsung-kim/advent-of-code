import copy


file_path = 'input_files/day6.txt'

with open(file_path, 'r') as file:
	day6_puzzle_input = file.read()

options = {"^": (">", (-1, 0)), ">": ("v", (0, 1)), "v": ("<", (1, 0)), "<": ("^", (0, -1))}


def in_bounds(grid, i, j) -> bool:
	return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def parse_grid(puzzle_input):
	grid = puzzle_input.strip().split('\n')
	return [list(line) for line in grid]


def part_one(puzzle_input):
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

	return map_pos  # Returns this so that we can reuse the potential map positions in part two.


def find_loop(grid, starting_pos):
	curr_pos = starting_pos
	visited = set()
	visited.add(curr_pos)

	while in_bounds(grid, curr_pos[0], curr_pos[1]):
		orientation = curr_pos[2]
		delta = options[orientation][1]
		ni, nj = curr_pos[0] + delta[0], curr_pos[1] + delta[1]

		if not in_bounds(grid, ni, nj):
			return 0  # Guard leaves the grid

		if grid[ni][nj] in ['#', 'O']:
			# Turn right
			curr_pos = (curr_pos[0], curr_pos[1], options[orientation][0])
		elif (ni, nj, orientation) in visited:
			return 1  # Loop detected
		else:
			# Move forward
			visited.add((ni, nj, orientation))
			curr_pos = (ni, nj, orientation)

	return 0


def part_two(puzzle_input, visited_map_positions) -> int:
	grid = parse_grid(puzzle_input)

	# Find starting position and orientation
	starting_pos = (-1, -1, None)
	for i in range(len(grid)):
		for j in range(len(grid[0])):
			if grid[i][j] in options:
				starting_orientation = grid[i][j]
				starting_pos = (i, j, starting_orientation)
				break

	assert starting_pos != (-1, -1, None)

	potential_loop_positions = 0

	for i in range(len(grid)):
		for j in range(len(grid[0])):
			if grid[i][j] not in ['#', '^', '>', 'v', '<'] and \
				(i, j) != (starting_pos[0], starting_pos[1]) and (i, j) in visited_map_positions:
				original_value = grid[i][j]
				grid[i][j] = 'O'

				if find_loop(grid, starting_pos):
					potential_loop_positions += 1

				grid[i][j] = original_value

	return potential_loop_positions


# https://adventofcode.com/2024/day/6
def main():
	visited_positions_map = part_one(day6_puzzle_input)
	print('Part One:', len(visited_positions_map))  # 4778
	print('Part Two:', part_two(day6_puzzle_input, visited_positions_map))  # 1618


if __name__ == '__main__':
	main()
