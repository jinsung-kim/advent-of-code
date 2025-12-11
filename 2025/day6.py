file_path = "input_files/day6.txt"

with open(file_path, 'r') as file:
	lines = [line.strip() for line in file if line.strip()]
	signs = lines[-1].split()
	nums = [list(map(int, l.split())) for l in lines[:-1]]


def part_one():
	s = lines[-1].split()
	n = [list(map(int, l.split())) for l in lines[:-1]]
	c = 0

	for i in range(len(n[0])):
		p = n[0][i]

		for j in range(1, len(n)):
			if s[i] == '*':
				p *= n[j][i]
			else:
				p += n[j][i]

		c += p

	return c


def part_two():
	pass
	# tl = open(file_path).read().splitlines()
	# s = tl[-1].split()
	# ns = tl[:-1]
	#
	# total = 0
	# sign_i = 0
	#
	# # Iterate columns (can use right -> left if desired)
	# for i in range(len(ns[0])):
	# 	curr_op = s[sign_i]
	# 	curr_nums = []
	#
	# 	for row in range(len(ns)):
	# 		cell = ns[row][i]
	# 		p = ''
	# 		for digit in reversed(cell):
	# 			if digit != ' ':
	# 				p += digit
	#
	# 		if p:
	# 			curr_nums.append(int(p))
	#
	# 	if curr_op == '*':
	# 		col_value = 1
	# 		for num in curr_nums:
	# 			col_value *= num
	# 	else:
	# 		col_value = sum(curr_nums)
	#
	# 	total += col_value
	# 	sign_i += 1
	#
	# return total


# https://adventofcode.com/2025/day/6
def main():
	print(part_one())  # 7644505810277
	print(part_two())  #


if __name__ == "__main__":
	main()
