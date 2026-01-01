import itertools
import z3

file_path = "input_files/day10.txt"

with open(file_path, 'r') as file:
	puzzle = file.read().strip().split('\n')
	inp = [line.split(' ') for line in puzzle]
	targets = [
		{i for i, light in enumerate(line[0][1:-1]) if light == '#'}
		for line in inp
	]
	voltages = [[int(v) for v in line[-1][1:-1].split(',')] for line in inp]
	buttons = [[set(map(int, c[1:-1].split(','))) for c in line[1:-1]] for line in inp]

def part_one(t, b):
	res = 0
	for target, btns in zip(t, b):
		found = False
		for c in range(1, len(btns) + 1):
			for attempt in itertools.combinations(btns, r=c):
				lights = set()
				for button in attempt:
					lights ^= button

				if lights == target:
					res += c
					found = True
					break
			if found:
				break

	return res


# o.O Couldn't even attempt this without YT
def part_two(b, v):
	total = 0
	for row_buttons, row_voltages in zip(b, v):
		o = z3.Optimize()
		vars = [z3.Int(f"n{i}") for i in range(len(row_buttons))]
		for var in vars:
			o.add(var >= 0)
		# Build equations per light
		for light_index, voltage in enumerate(row_voltages):
			equation = 0
			for bi, button in enumerate(row_buttons):
				if light_index in button:
					equation += vars[bi]
			o.add(equation == voltage)
		o.minimize(sum(vars))
		o.check()
		# Use model_completion=True to guarantee concrete numbers
		row_total = o.model().eval(sum(vars), model_completion=True).as_long()
		total += row_total
	return total


# https://adventofcode.com/2025/day/10
def main():
	print(part_one(targets, buttons))  # 436
	print(part_two(buttons, voltages))  # 14999


if __name__ == "__main__":
	main()
