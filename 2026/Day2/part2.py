with open("input.txt", mode="r") as file:
	lines = file.readlines()

program = lines[0].strip()
colors = "roygbv"
order = "rvbgyo" ## here is the trick !

counts = {}
for c in program:
	if c not in counts:
		counts[c] = 1
	else:
		n = counts.get(c)
		counts[c] = n + 1

pos = 0

print("Counts: ", counts)

for color in order:
	while counts.get(color, 0) > 0:
		pos += 1
		while colors[pos % 6] != color:
			pos += 1
		counts[color] = counts[color] - 1

print("Result: ", pos)
