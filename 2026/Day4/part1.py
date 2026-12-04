with open("input.txt", mode="r") as file:
	lines = file.readlines()

def shortest_instructions(barcode):
	n = len(barcode)
	for p in range(1, n + 1):
		ok = True
		pattern = [None] * p
		for i, instruction in enumerate(barcode):
			if instruction == "?":
				continue
			j = i % p
			if pattern[j] is None:
				pattern[j] = instruction
			elif pattern[j] != instruction:
				ok = False
				break
		if ok:
			return p
	return n

result = 0
for line in lines:
	barcode = line.strip()
	if not barcode:
		continue
	result += shortest_instructions(barcode)

print("Result:", result)
