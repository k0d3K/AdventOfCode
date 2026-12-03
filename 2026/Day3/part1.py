with open("input.txt", mode="r") as file:
	lines = file.readlines()

trees = set()
rows = {}

for r, line in enumerate(lines):
	line = line.strip()
	if not line:
		continue

	columns = []
	for c, char in enumerate(line):
		if char == "#":
			trees.add((r, c))
			columns.append(c)

	rows[r] = columns

squares = 0

for row, columns in rows.items():
	for i in range(len(columns)):
		for j in range(i + 1, len(columns)):
			col1 = columns[i]
			col2 = columns[j]
			square_size = c2 - c1
			next_row = row + square_size

			if (next_row, col1) in trees and (next_row, col2) in trees:
				squares += 1

print("Result: ", squares)
