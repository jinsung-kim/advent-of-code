import copy

file_path = "input_files/day04.txt"

with open(file_path, 'r') as file:
	pi = file.read().strip()
	rows = pi.split('\n')
	m = [list(row) for row in rows]
	day4_puzzle_input = m


dirs = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, -1), (-1, 1), (1, 1), (-1, -1)]


def in_bounds(g, i, j):
	return 0 <= i < len(g) and 0 <= j < len(g[0])

def remove_paper(puzzle_input):
	counter = 0
	for i in range(len(puzzle_input)):
		for j in range(len(puzzle_input[0])):
			if puzzle_input[i][j] == '@':
				nearby_c = 0
				for d in dirs:
					ni, nj = i + d[0], j + d[1]

					if in_bounds(puzzle_input, ni, nj) and puzzle_input[ni][nj] == '@':
						nearby_c += 1

						if nearby_c >= 4:
							break

				if nearby_c <= 3:
					counter += 1
					puzzle_input[i][j] = '.'

	return counter

def part_two(puzzle_input):
	c = 0
	while True:
		counter = remove_paper(puzzle_input)
		c += counter

		if counter == 0:
			break

	return c


# # https://adventofcode.com/2025/day/4
def main():
	og_pi = copy.deepcopy(day4_puzzle_input)  # 2720
	print(remove_paper(og_pi))
	og_pi = copy.deepcopy(day4_puzzle_input)  # 8354
	print(part_two(og_pi))


if __name__ == "__main__":
	main()
