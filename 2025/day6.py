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
	tl = open(file_path).read().splitlines()
	s = tl[-1].split()
	ns = tl[:-1]

	total, curr = 0, 0
	start = max(len(row) for row in ns) - 1
	s_index = len(s) - 1

	while start >= 0:
		is_separator = True
		for i in range(len(ns)):
			if start < len(ns[i]) and ns[i][start] != ' ':
				is_separator = False
				break

		if is_separator:
			start -= 1
			s_index -= 1
			total += curr
			curr = 0
			continue

		# Go through all rows to add up the number from top -> down.
		num = ""
		for i in range(len(ns)):
			try:
				if ns[i][start] != ' ':
					num += ns[i][start]
			except IndexError:
				continue

		# Done iterating through row. Run the operation.
		curr_sign = s[s_index]
		print(curr_sign, int(num))
		if curr_sign == "*":
			if curr == 0:
				curr = 1

			curr *= int(num)
		else:
			curr += int(num)
		start -= 1

	# Anything left in the left-most problem.
	total += curr

	return total


# https://adventofcode.com/2025/day/6
def main():
	print(part_one())  # 7644505810277
	print(part_two())  # 12841228084455


if __name__ == "__main__":
	main()
