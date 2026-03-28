file_path = "input_files/day08.txt"

with open(file_path, 'r') as file:
	day8_puzzle_input = file.read()


def parse_grid(puzzle_input):
	grid = puzzle_input.strip().split('\n')

	parsed_grid = []

	for line in grid:
		parsed_grid.append([c for c in line])

	return parsed_grid


def generate_antinode_positions(antennas, ng, harmonic=False):
	antinode_set = set()

	def in_bounds(i, j):
		return 0 <= j < len(ng) and 0 <= i < len(ng[0])

	for a in range(len(antennas)):
		for b in range(a + 1, len(antennas)):
			i1, j1 = antennas[a]
			i2, j2 = antennas[b]

			di, dj = i2 - i1, j2 - j1

			if harmonic:
				# Walk backwards from (i1, j1)
				pi, pj = i1, j1
				while in_bounds(pi, pj):
					antinode_set.add((pi, pj))
					pi -= di
					pj -= dj

				# Walk forwards from (i2, j2)
				pi, pj = i2, j2
				while in_bounds(pi, pj):
					antinode_set.add((pi, pj))
					pi += di
					pj += dj
			else:
				# Part 1: only one step each way
				pi, pj = i1 - di, j1 - dj
				if in_bounds(pi, pj):
					antinode_set.add((pi, pj))

				pi, pj = i2 + di, j2 + dj
				if in_bounds(pi, pj):
					antinode_set.add((pi, pj))

	return antinode_set


def part_one(puzzle_input):
	ng = parse_grid(puzzle_input)
	antinode_map = {}  # char -> list of (i, j)

	for j in range(len(ng)):
		for i in range(len(ng[0])):
			if ng[j][i] != '.':
				c = ng[j][i]
				antinode_map.setdefault(c, []).append((i, j))

	antinode_set = set()
	for antennas in antinode_map.values():
		antinode_set |= generate_antinode_positions(antennas, ng, harmonic=False)

	return len(antinode_set)


def part_two(puzzle_input):
	ng = parse_grid(puzzle_input)
	antinode_map = {}  # char -> list of (i, j)

	for j in range(len(ng)):
		for i in range(len(ng[0])):
			if ng[j][i] != '.':
				c = ng[j][i]
				antinode_map.setdefault(c, []).append((i, j))

	antinode_set = set()
	for antennas in antinode_map.values():
		antinode_set |= generate_antinode_positions(antennas, ng, harmonic=True)

	return len(antinode_set)


# https://adventofcode.com/2024/day/8
def main():
	print('Part One:', part_one(day8_puzzle_input))  # 276
	print('Part Two:', part_two(day8_puzzle_input))  # 991


if __name__ == '__main__':
	main()
