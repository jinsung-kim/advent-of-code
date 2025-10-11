file_path = "input_files/day10.txt"

with open(file_path, 'r') as file:
	day10_puzzle_input = [list(line) for line in file.read().strip().splitlines()]


d = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def in_bounds(i, j, p):
	return 0 <= i < len(p) and 0 <= j < len(p[0])


def part_one(grid):
	res = 0

	def dfs(r, c, visited, summits):
		if grid[r][c] == '9':
			summits.add((r, c))
			return

		total = 0
		for dr, dc in d:
			nr, nc = r + dr, c + dc
			if in_bounds(nr, nc, grid) and (nr, nc) not in visited:
				if int(grid[nr][nc]) == int(grid[r][c]) + 1:
					dfs(nr, nc, visited | {(nr, nc)}, summits)
		return total

	for r in range(len(grid)):
		for c in range(len(grid[0])):
			if grid[r][c] == '0':
				summits = set()
				dfs(r, c, {(r, c)}, summits)
				res += len(summits)

	return res


def part_two(grid):
	res = 0

	def dfs(r, c, visited):
		if grid[r][c] == '9':
			return 1

		total = 0
		for dr, dc in d:
			nr, nc = r + dr, c + dc
			if in_bounds(nr, nc, grid) and (nr, nc) not in visited:
				if int(grid[nr][nc]) == int(grid[r][c]) + 1:
					total += dfs(nr, nc, visited | {(nr, nc)})

		return total

	for r in range(len(grid)):
		for c in range(len(grid[0])):
			if grid[r][c] == '0':
				res += dfs(r, c, {(r, c)})

	return res


# https://adventofcode.com/2024/day/10
def main():
	print('Part One:', part_one(day10_puzzle_input))
	print('Part Two:', part_two(day10_puzzle_input))


if __name__ == '__main__':
	main()
