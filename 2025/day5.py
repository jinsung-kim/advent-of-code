file_path = "input_files/day5.txt"

with open(file_path, 'r') as file:
	lines = [line.strip() for line in file if line.strip()]

	ranges = []
	values = []

	for line in lines:
		if "-" in line:
			start, end = map(int, line.split("-"))
			ranges.append((start, end))
		else:
			values.append(int(line))


def part_one(fresh_ids, ingredients):
	count = 0

	for ingredient in ingredients:
		for lo, hi in fresh_ids:
			if lo <= ingredient <= hi:
				count += 1
				break

	return count


# Brute force doesn't work here.
# Classic AoC :D
def part_two(fresh_ids):
	fresh_ids.sort()
	merged = [fresh_ids[0]]

	for curr_start, curr_end in fresh_ids[1:]:
		last_start, last_end = merged[-1]

		if curr_start > last_end:
			merged.append((curr_start, curr_end))
		else:
			merged[-1] = (last_start, max(curr_end, last_end))

	c = 0

	for lo, hi in merged:
		c += (hi - lo + 1)

	return c



# # https://adventofcode.com/2025/day/5
def main():
	print(part_one(ranges, values))  # 739
	print(part_two(ranges))  # 344486348901788


if __name__ == "__main__":
	main()
