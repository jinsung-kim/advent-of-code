file_path = 'input_files/day05.txt'

with open(file_path, 'r') as file:
	day5_puzzle_input = file.read()


def parse_rules(puzzle_input):
	pages = puzzle_input.split('\n\n')
	rules = pages[0]
	updates = pages[1]

	rules = [[int(x) for x in line.split('|')] for line in rules.split('\n')]
	updates = [[int(x) for x in line.split(',')] for line in updates.split('\n')]

	return rules, updates


def process_ruleset(update, rule_set) -> int:
	read = set()

	# Validate ruleset.
	for n in update:
		if n in rule_set and len(rule_set[n].intersection(read)) > 0:
			return 0
		read.add(n)

	return update[len(update) // 2]


def build_ruleset(rules) -> dict:
	rule_set = dict()

	for rule in rules:
		a, b = rule[0], rule[1]
		if a not in rule_set:
			rule_set[a] = set()

		rule_set[a].add(b)

	return rule_set


def part_one(puzzle_input):
	rules, updates = parse_rules(puzzle_input)
	rule_set = build_ruleset(rules)

	valid_update_sum = 0
	for update in updates:
		valid_update_sum += process_ruleset(update, rule_set)

	return valid_update_sum


def find_invalid_index(update, rule_set, ind) -> int:
	n = update[ind]

	if n not in rule_set:
		return -1

	for i in range(ind):
		if update[i] in rule_set[n]:
			return i

	return -1


def correct_update(update, rule_set) -> list:
	p = -1

	for i in range(len(update)):
		p = find_invalid_index(update, rule_set, i)

		if p != -1:
			update = update[:p] + [update[i]] + update[p:i] + update[i + 1:]
			break

	if p == -1:
		return update

	return correct_update(update, rule_set)


def part_two(puzzle_input):
	rules, updates = parse_rules(puzzle_input)

	rule_set = build_ruleset(rules)

	invalid_update_fixed_sum = 0

	for update in updates:
		p = process_ruleset(update, rule_set)
		if p != 0:
			continue
		else:
			u = correct_update(update, rule_set)
			invalid_update_fixed_sum += u[len(u) // 2]

	return invalid_update_fixed_sum


# https://adventofcode.com/2024/day/5
def main():
	print('Part One:', part_one(day5_puzzle_input))  # 6498
	print('Part Two:', part_two(day5_puzzle_input))  # 5017


if __name__ == '__main__':
	main()
