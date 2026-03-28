file_path = 'input_files/day04.txt'

with open(file_path, 'r') as file:
	day4_puzzle_input = file.read()

dirs = [
	(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)
]

target_word = "XMAS"


def parse_to_graph(puzzle_input):
	return [list(line) for line in puzzle_input.strip().split("\n")]


def in_bounds(g, i, j):
	return 0 <= i < len(g) and 0 <= j < len(g[0])


def part_one(puzzle_input):
	g = parse_to_graph(puzzle_input)
	total_xmas_count = 0

	assert len(g) != 0

	for i in range(len(g)):
		for j in range(len(g[0])):
			if g[i][j] == target_word[0]:
				for d in dirs:
					t = 1
					ni, nj = i, j
					while t < len(target_word):
						ni, nj = ni + d[0], nj + d[1]
						if not in_bounds(g, ni, nj) or g[ni][nj] != target_word[t]:
							break
						t += 1
					if t == len(target_word):
						total_xmas_count += 1

	return total_xmas_count


def part_two(puzzle_input):
	g = parse_to_graph(puzzle_input)

	def check(i, j):
		if g[i][j] != 'A':
			return False

		ul = g[i - 1][j - 1]
		ur = g[i - 1][j + 1]
		dl = g[i + 1][j - 1]
		dr = g[i + 1][j + 1]

		return ''.join(sorted([ul, ur, dl, dr])) == 'MMSS' and ul != dr

	assert len(g) != 0

	return sum(check(i, j) for i in range(1, len(g) - 1) for j in range(1, len(g[0]) - 1))


def main():
	print('Part One:', part_one(day4_puzzle_input))  # 2599
	print('Part Two:', part_two(day4_puzzle_input))  # 2599


if __name__ == '__main__':
	main()
