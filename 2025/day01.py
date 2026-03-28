file_path = "input_files/day01.txt"

with open(file_path, 'r') as file:
	day1_puzzle_input = file.read().strip().split('\n')

def part_one(puzzle_input):
	pos, cnt = 50, 0

	for turn in puzzle_input:
		if turn is None:
			break

		direction, ticks = turn[0], (int(turn[1:]) % 100) # 100 is a full rotation

		if direction == 'L':
			pos -= ticks

			if pos < 0:
				pos += 100
		else:
			pos += ticks

			if pos > 99:
				pos -= 100

		if pos == 0:
			cnt += 1

	return cnt


def part_two(puzzle_input):
	pos, cnt = 50, 0

	for turn in puzzle_input:
		if turn is None:
			break

		direction, ticks = turn[0], int(turn[1:])
		rounds = ticks // 100

		if direction == 'L':
			if rounds > 0:
				cnt += rounds

			pos -= (ticks % 100)

			if pos < 0:
				pos += 100
				cnt += 1
		else:
			if rounds > 0:
				cnt += rounds

			pos += (ticks % 100)

			if pos > 99:
				pos -= 100
				cnt += 1

	return cnt


# https://adventofcode.com/2025/day/1
def main():
	print(part_one(day1_puzzle_input)) # 1154
	print(part_two(day1_puzzle_input)) # 6819

if __name__ == '__main__':
	main()
