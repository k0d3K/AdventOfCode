from itertools import product

with open("input.txt", mode="r") as file:
	line = file.read()

buttons = line.strip().replace("]", "").replace("[", "").split(" ")

def calculate(comb):
	result = 0
	for inst in comb:
		if inst == "oct":
			result = int(oct(result)[2:])
			continue
		elif inst == "bksp":
			result = result // 10
			continue
		number = int("".join([char for char in inst if char.isdigit()]))
		if "*" in inst:
			result = result * number
		elif "/" in inst:
			result = result // number 
		elif "->" in inst:
			f = inst[0]
			t = inst[-1]
			result = int(str(result).replace(f, t))
		else:
			result = 10 * result + number
	return(result)

numbers=set()
for size in range(1, 4):
	for comb in product(buttons, repeat=size):
		res = calculate(comb)
		print(comb, res)
		numbers.add(res)
		print("---Next---")

print (numbers)
result = sum(numbers)
print(result)
