with open("input.txt", mode="r") as file:
	lines = file.readlines()

trees = set()

for i, line in enumerate(lines):
	line = line.strip()
	if not line:
		continue

	for j, char in enumerate(line):
		if char == "#":
			trees.add((i, j))

tree_list = list(trees)
squares = 0

for i in range(len(tree_list)):
	r1, c1 = tree_list[i]
	for j in range(i + 1, len(tree_list)):
		r2, c2 = tree_list[j]
		dr = r2 - r1
		dc = c2 - c1

		# Check if the two next corner ar on a real cell
		if (r1 + r2 - dc) % 2 != 0 or (c1 + c2 + dr) % 2 != 0:
			continue

		# Calculate the position of the two other corners
		b = ((r1 + r2 - dc) // 2, (c1 + c2 + dr) // 2)
		d = ((r1 + r2 + dc) // 2, (c1 + c2 - dr) // 2)

		if b in trees and d in trees:
			squares += 1

print("Result: ", squares // 2)
