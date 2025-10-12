from functools import lru_cache


file_path = "input_files/day11.txt"

with open(file_path, 'r') as file:
	day11_puzzle_input = file.read().strip().split(' ')


def blink(n):
	if n == '0':
		return ["1"]
	elif len(n) % 2 == 0:
		mid = len(n) // 2
		return [n[:mid], str(int(n[mid:]))]
	return [str(int(n) * 2024)]


def part_one(line, blinks):
	t = line
	for _ in range(blinks):
		nt = []
		for v in t:
			nt.extend(blink(v))

		t = nt

	return len(t)


def part_two(line, blinks):
	@lru_cache(maxsize=None)
	def count(n, steps):
		if steps == 0:
			return 1
		return sum(count(cn, steps - 1) for cn in blink(n))

	return sum(count(n, blinks) for n in line)


# https://adventofcode.com/2024/day/11
def main():
	print('Part One:', part_one(day11_puzzle_input, 25))  # 198075
	print('Part Two:', part_two(day11_puzzle_input, 75))  # 235571309320764


if __name__ == '__main__':
	main()
