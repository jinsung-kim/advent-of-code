from math import sqrt, pow
from collections import Counter
import heapq

file_path = "input_files/day8.txt"

with open(file_path, 'r') as file:
	inp = file.read().strip().split('\n')
	coords = []

	for line in inp:
		l = line.split(',')
		(x, y, z) = int(l[0]), int(l[1]), int(l[2])
		coords.append((x, y, z))


class UnionFind:
	def __init__(self, n):
		self.parent = list(range(n))
		self.size = [1] * n

	def find(self, a):
		# Optimization (flattening)
		if self.parent[a] != a:
			self.parent[a] = self.find(self.parent[a])
		return self.parent[a]

	def union(self, a, b):
		ra = self.find(a)
		rb = self.find(b)

		if ra == rb:
			return False

		if self.size[ra] < self.size[rb]:
			ra, rb = rb, ra

		self.parent[rb] = ra
		self.size[ra] += self.size[rb]
		return True


def euclidean_distance(a, b):
	(ax, ay, az) = a
	(bx, by, bz) = b

	return sqrt(pow(bx - ax, 2) + pow(by - ay, 2) + pow(bz - az, 2))

def part_one(coordinates):
	pq = []
	for i in range(len(coordinates)):
		for j in range(i + 1, len(coordinates)):
			d = euclidean_distance(coordinates[i], coordinates[j])
			heapq.heappush(pq, (d, i, j))

	uf = UnionFind(len(coordinates))

	pairs_checked = 0
	while pairs_checked < 1000 and pq:
		_, a, b = heapq.heappop(pq)
		uf.union(a, b)
		pairs_checked += 1

	counts = Counter()
	for i in range(len(coordinates)):
		counts[uf.find(i)] += 1

	sizes = sorted(counts.values(), reverse=True)
	return sizes[0] * sizes[1] * sizes[2]


def part_two(coordinates):
	pq = []
	for i in range(len(coordinates)):
		for j in range(i + 1, len(coordinates)):
			d = euclidean_distance(coordinates[i], coordinates[j])
			heapq.heappush(pq, (d, i, j))

	uf = UnionFind(len(coordinates))

	last_edge = None
	while pq:
		_, a, b = heapq.heappop(pq)
		if uf.union(a, b):
			last_edge = (a, b)
		if len(set(uf.find(k) for k in range(len(coordinates)))) == 1:
			break
	a, b = last_edge
	return coordinates[a][0] * coordinates[b][0]


# https://adventofcode.com/2025/day/8
def main():
	print(part_one(coords))  # 57970
	print(part_two(coords))  # 8520040659


if __name__ == "__main__":
	main()
