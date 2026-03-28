file_path = "input_files/day02.txt"

with open(file_path, 'r') as file:
	day2_puzzle_input = file.read().strip().split(',')


def solve(puzzle_input, part_two=False):
	ranges = []
	for span in puzzle_input:
		ranges.append(tuple(int(i) for i in span.split('-')))

	invalids = []
	pset = set()

	for (low, hi) in ranges:
		for n in range(low, hi + 1):
			sn = str(n)
			frag_len = len(sn) // 2 # max size of fragment to match condition

			for i in range(1, frag_len + 1):
				if len(sn) % i != 0: continue # can't divide evenly
				chunk = sn[:i]

				rn =  len(sn) // i

				if chunk * rn == sn:
					if part_two:
						pset.add(n)
					elif rn == 2:
						invalids.append(n)

	if part_two:
		return sum(pset)
	else:
		return sum(invalids)


# https://adventofcode.com/2025/day/2
def main():
	print(solve(day2_puzzle_input))  # 28146997880
	print(solve(day2_puzzle_input, True))  # 40028128307


if __name__ == '__main__':
	main()
