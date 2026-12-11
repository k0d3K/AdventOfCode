with open("input.txt") as file:
	lines = file.readlines()

result = 2026
for line in lines:
	arg = line.strip().split()
	print(arg)
	if len(arg) == 5 or (arg[7] == '>' and result > int(arg[8])) or (arg[7] == '<' and result < int(arg[8])):
		if arg[3] == '+':
				result += int(arg[4])
		else:
				result = int(arg[2]) - result

print(result)
