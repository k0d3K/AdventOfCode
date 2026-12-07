import sympy as sp

with open("input.txt", mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

positions = {}
def pos(name):
	if name not in positions:
		positions[name] = (sp.Symbol(name + "_x"), sp.Symbol(name + "_y"))
	return positions[name]

equations = []

for line in lines:
	words = line.split()
	if not words:
		continue
	target = pos(words[0])

	if words[2] == "at":
		x, y = map(int, words[3].split(","))
		equations += [target[0] - x, target[1] - y]
	elif words[3] == "from":
		dx, dy = map(int, words[2].split(","))
		origin = pos(words[4])
		equations += [target[0] - origin[0] - dx, target[1] - origin[1] - dy]
	else:
		a, b = pos(words[3]), pos(words[5])
		equations += [2 * target[0] - a[0] - b[0], 2 * target[1] - a[1] - b[1]]

unknowns = [s for pair in positions.values() for s in pair]
(values,) = sp.linsolve(equations, unknowns)
solution = dict(zip(unknowns, values))

x_x, x_y = positions["X"]
print(f"X is at {solution[x_x]},{solution[x_y]}")
