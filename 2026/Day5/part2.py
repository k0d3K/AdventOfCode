from itertools import product

with open("input.txt", mode="r") as file:
	line = file.read()

buttons = line.strip().replace("]", "").replace("[", "").split(" ")

def press_button(result, inst):
	if inst == "oct":
		return int(oct(result)[2:])
	elif inst == "bksp":
		return result // 10
	number = int("".join([char for char in inst if char.isdigit()]))
	if "*" in inst:
		return result * number
	elif "/" in inst:
		return result // number 
	elif "->" in inst:
		f = inst[0]
		t = inst[-1]
		return int(str(result).replace(f, t))
	return 10 * result + number


## BFS
seen = {0}
stack = [0]

while stack:
	state = stack.pop()
	for btn in buttons:
		next = press_button(state, btn)
		if next < 10000 and next not in seen:
			seen.add(next)
			stack.append(next)

print (seen)
result = sum(seen)
print(result)
