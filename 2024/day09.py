file_path = "input_files/day09.txt"

with open(file_path, 'r') as file:
	day9_puzzle_input = file.read().strip()


def part_one(puzzle_input):
	nums = [int(c) for c in puzzle_input]
	disk = []
	fid = 0

	for i, n in enumerate(nums):
		if i % 2 == 0:
			disk += [fid] * n
			fid += 1
		else:
			disk += [-1] * n

	blanks = [i for i, n in enumerate(disk) if n == -1]

	for i in blanks:
		while disk[-1] == -1:
			disk.pop()
		if len(disk) <= i:
			break
		disk[i] = disk.pop()

	return sum(i * n for i, n in enumerate(disk))


def part_two(puzzle_input):
	nums = [int(n) for n in puzzle_input]
	files = {}
	fid = 0
	pos = 0
	blanks = []

	for i, n in enumerate(nums):
		if i % 2 == 0:
			files[fid] = (pos, n)
			fid += 1
		else:
			if n == 0:
				continue
			blanks.append((pos, n))
		pos += n

	while fid > 0:
		fid -= 1
		pos, size = files[fid]

		for i, (s, l) in enumerate(blanks):
			if s >= pos:
				blanks = blanks[:i]
				break
			if size <= l:
				files[fid] = (s, size)
				if size == l:
					blanks.pop(i)
				else:
					blanks[i] = (s + size, l - size)
				break

	res = 0
	for fid, (pos, size) in files.items():
		for x in range(pos, pos + size):
			res += fid * x

	return res


# https://adventofcode.com/2024/day/9
def main():
	print('Part One:', part_one(day9_puzzle_input))  # 6330095022244
	print('Part Two:', part_two(day9_puzzle_input))  # 6359491814941


if __name__ == '__main__':
	main()
