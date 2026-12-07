file_path = "input_files/day06.txt"

from collections import defaultdict, deque

with open(file_path, "r") as file:
    day_puzzle_input = file.read().strip().split("\n")


def build_graph(pi):
    g = defaultdict(list)

    for line in pi:
        c1, c2 = line.split("-")
        c1 = int(c1)
        c2 = list(map(int, c2.split(",")))

        for c in c2:
            g[c].append(c1)

        g[c1].extend(c2)

    return g


def part_one(puzzle_input):
    g = build_graph(puzzle_input)
    p = [node for node, connections in g.items() if len(connections) < 4]
    v = set(p)
    q = deque(p)
    last_node = None

    while q:
        curr = q.popleft()
        last_node = curr
        for tmp in g[curr]:
            if tmp not in v:
                v.add(tmp)
                q.append(tmp)

    return last_node


def part_two(puzzle_input):
    anchors = [
        (1, (47, 30)),
        (2, (29, 59)),
        (3, (56, 35)),
    ]


# https://adventofcode.com/2026/day/6
def main():
    print(part_one(day_puzzle_input))  # 1631
    print(part_two(day_puzzle_input))


if __name__ == "__main__":
    main()
