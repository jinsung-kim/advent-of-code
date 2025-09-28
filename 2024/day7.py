file_path = "input_files/day7.txt"

with open(file_path, 'r') as file:
	day7_puzzle_input = file.read()


def parse_grid(puzzle_input):
	grid = puzzle_input.strip().split('\n')

	parsed_grid = []

	for line in grid:
		line_split = line.split(':')
		target_num = int(line_split[0])
		nums = [int(x) for x in line_split[1].strip().split(' ')]

		parsed_grid.append([target_num, nums])

	return parsed_grid


def can_sum_target(t, nums):
	def dfs(ind, curr):
		if ind == len(nums):
			return curr == t

		if dfs(ind + 1, curr + nums[ind]) or dfs(ind + 1, curr * nums[ind]):
			return True

		return False

	return dfs(1, nums[0])


def can_sum_target_with_concat(t, nums):
	n = len(nums)

	def dfs(ind, acc, curr):
		if ind == n:
			return acc + int(curr) == t

		# 1. Concatenate → extend current token
		if dfs(ind + 1, acc, curr + str(nums[ind])):
			return True

		# 2. Commit current with +
		if dfs(ind + 1, acc + int(curr), str(nums[ind])):
			return True

		# 3. Commit current with *
		if dfs(ind + 1, acc * int(curr), str(nums[ind])):
			return True

		return False

	return dfs(1, 0, str(nums[0]))


def part_one(puzzle_input):
	cal_result = 0
	grid = parse_grid(puzzle_input)

	for line in grid:
		t, nums = line[0], line[1]

		if can_sum_target(t, nums):
			cal_result += t

	return cal_result


def part_two(puzzle_input):
	cal_result = 0
	grid = parse_grid(puzzle_input)

	for line in grid:
		t, nums = line[0], line[1]

		if can_sum_target_with_concat(t, nums):
			cal_result += t

	return cal_result


# https://adventofcode.com/2024/day/7
def main():
	print(part_one(day7_puzzle_input))  # 303876485655
	print(part_two(day7_puzzle_input))


if __name__ == '__main__':
	main()
