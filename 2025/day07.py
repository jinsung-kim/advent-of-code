from collections import Counter

file_path = "input_files/day07.txt"

with open(file_path, 'r') as file:
	day7_puzzle_input = file.read().strip().split('\n')


def simulate(g):
	ps = []
	splits, tc = 0, 0
	timelines = Counter()

	si = g[0].find('S')
	ps.append((0, si)) # Starting point
	timelines[(0, si)] = 1

	while len(ps) > 0:
		next_row = []
		for (i, j) in ps:
			if i + 1 == len(g):
				tc += timelines.get((i, j))
				continue
			elif g[i + 1][j] == '^': # Sim split
				next_row.append((i + 1, j - 1))
				next_row.append((i + 1, j + 1))
				timelines[(i + 1, j - 1)] += timelines[(i, j)]
				timelines[(i + 1, j + 1)] += timelines[(i, j)]
				splits += 1
			else: # Sim gravity
				timelines[(i + 1, j)] += timelines[(i, j)]
				next_row.append((i + 1, j))
		ps = list(set(next_row))

	return splits, tc


# https://adventofcode.com/2025/day/7
def main():
	(splits, timelines) = simulate(day7_puzzle_input)
	print(splits)  # 1518
	print(timelines)  # 25489586715621


if __name__ == "__main__":
	main()
