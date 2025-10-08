file_path = "input_files/day9.txt"

with open(file_path, 'r') as file:
	day9_puzzle_input = file.read().strip()


def part_one(puzzle_input):
	nums = [int(c) for c in puzzle_input]
	res = 0
	pos = 0

	j = len(nums) - 1
	if j % 2 == 1:
		j -= 1

	for i, n in enumerate(nums):
		if i % 2 == 0:
			fid = i // 2
			for _ in range(n):
				res += pos * fid
				pos += 1
		else:
			for _ in range(n):
				while j >= 0 and (j <= i or nums[j] == 0):
					j -= 2
				if j < 0:
					break
				fid = j // 2
				res += pos * fid
				nums[j] -= 1
				pos += 1

	return res


def part_two(puzzle_input):
	pass


# https://adventofcode.com/2024/day/9
def main():
	print('Part One:', part_one(day9_puzzle_input))  # 6330095022244
	print('Part Two:', part_two(day9_puzzle_input))


if __name__ == '__main__':
	main()
