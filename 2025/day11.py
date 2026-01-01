from functools import cache

file_path = "input_files/day11.txt"

with open(file_path, 'r') as file:
	day_puzzle_input = file.read().strip().split('\n')
	graph = {}
	for line in day_puzzle_input:
		v = line.split(": ")
		graph.update({v[0]:v[1].split()})


@cache
def count(src, dst):
	if src == dst: return 1
	return sum(count(x, dst) for x in graph.get(src, []))

@cache
# Alternatively, can do count("svr", "fft") * count("fft", "dac") * count("dac", "out")
# and vice versa to calculate total paths.
def count_two(src, dst, dac_visited, fft_visited):
	if src == dst:
		return int(dac_visited and fft_visited)
	dac_visited |= (src == 'dac')
	fft_visited |= (src == 'fft')

	return sum(count_two(x, dst, dac_visited, fft_visited) for x in graph.get(src, []))

# https://adventofcode.com/2025/day/11
def main():
	print(count("you", "out"))  # 719
	print(count_two("svr", "out", False, False))  # 337433554149492


if __name__ == "__main__":
	main()
