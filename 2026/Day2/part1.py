with open("input.txt", mode="r") as file:
	lines = file.readlines()

program = lines[0].strip()
colors = "roygbv"

pos = 0

print("Start: ", pos)

for i in program:
	pos += 1
	print("Search for" , i)
	while colors[pos%6] != i:
		pos += 1
	print("Found", pos)

print("Result: ", pos)
