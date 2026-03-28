file_path = "input_files/day03.txt"

with open(file_path, 'r') as file:
	day3_puzzle_input = file.read().strip().split('\n')


def find_max(row):
	ind, curr = 0, int(row[0])
	for i, ch in enumerate(row):
		d = int(ch)
		if d > curr:
			curr = d
			ind = i
			if d == 9:
				break
	return ind, curr


# In hindsight, this can be cleaned up to use part_two's approach.
# Leaving as this was my initial thought process. Did not consider the (N - k) pattern.
def part_one(puzzle_input):
	jolt_total = 0

	for line in puzzle_input:
		# Greedy search for max
		max_ind, curr_max = find_max(line)

		reverse = False
		# Determine where to look for the second digit
		if max_ind == len(line) - 1:
			# max digit is last -> search everything except last
			second_slice = line[:-1]
			reverse = True
		else:
			# search after the max digit
			second_slice = line[max_ind + 1:]

		_, second = find_max(second_slice)

		if reverse:
			jolt_total += (second * 10) + curr_max
		else:
			jolt_total += curr_max * 10 + second

	return jolt_total


def part_two(puzzle_input):
	jolt_total = 0

	for line in puzzle_input:
		start, remaining = 0, 12
		jolts = []

		while remaining != 0:
			ind, curr = find_max(line[start: len(line) - remaining + 1])
			start = start + ind + 1
			jolts.append(str(curr))
			remaining -= 1

		jolt_total += int("".join(jolts))

	return jolt_total

# https://adventofcode.com/2025/day/3
def main():
	print(part_one(day3_puzzle_input))  # 17113
	print(part_two(day3_puzzle_input))  # 169709990062889

if __name__ == '__main__':
	main()