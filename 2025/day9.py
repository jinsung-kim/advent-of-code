from math import inf


file_path = "input_files/day9.txt"

with open(file_path, 'r') as file:
	day9_puzzle_input = file.read().strip().split('\n')
	point_iter = iter(day9_puzzle_input)
	coordinates = [
		(int(point.split(',')[0]), int(point.split(',')[1]))
		for point in day9_puzzle_input
	]


def part_one(coords):
	ma = 0

	for i, (x, y) in enumerate(coords):
		for j in range(i + 1, len(coords)):
			bx, by = coords[j]
			ma = max(ma, (abs(by - y) + 1) * (abs(bx - x) + 1))

	return ma


def part_two(coords):
	def is_valid_rectangle(a, b, d, vert_lines, hor_lines):
		ax, ay = a
		bx, by = b
		x_min, x_max = min(ax, bx), max(ax, bx)
		y_min, y_max = min(ay, by), max(ay, by)

		corners = [(x_min, y_min), (x_min, y_max), (x_max, y_min), (x_max, y_max)]

		for corner in corners:
			if corner not in d and not is_point_in_polygon(corner, vert_lines):
				return False

		for y, sx, ex in hor_lines:
			# Is the polygon inside and overlapping horizontally
			if y_min < y < y_max and not (ex <= x_min or sx >= x_max):
				return False

		for x, sy, ey in vert_lines:
			# Is the polygon inside and overlapping vertically
			if x_min < x < x_max and not (ey <= y_min or sy >= y_max):
				return False

		return True


	# Edge counting
	def is_point_in_polygon(p, lines):
		x, y = p
		inside = False
		for px, ay, by in lines:
			if px > x and ay <= y < by:
				inside = not inside

		return inside

	res = 0
	n = len(coords)
	vl, hl = [], []

	for i in range(n):
		ax, ay = coords[i]
		bx, by = coords[(i + 1) % n]

		if ax == bx:  # vert line
			min_y = min(ay, by)
			max_y = max(ay, by)
			vl.append((ax, min_y, max_y))
		else:
			min_x = min(ax, bx)
			max_x = max(ax, bx)
			hl.append((ay, min_x, max_x))

	sd = set(coords)

	for i in range(n):
		for j in range(i + 1, n):
			w = abs(coords[i][1] - coords[j][1]) + 1
			h = abs(coords[i][0] - coords[j][0]) + 1

			if res > w * h:
				continue

			if is_valid_rectangle(coords[i], coords[j], sd, vl, hl):
				res = w * h

	return res

# https://adventofcode.com/2025/day/9
def main():
	print(part_one(coordinates))  # 4741451444
	print(part_two(coordinates))  # 1562459680


if __name__ == "__main__":
	main()
