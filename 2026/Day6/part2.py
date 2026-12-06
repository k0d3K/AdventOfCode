from math import sqrt
import copy

with open("input.txt", mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

links = {}

for line in lines:
	id, c = line.split("-")
	links[id] = c.split(",")

for id in list(links):
	for next in links[id]:
		if next not in links:
			links[next] = [id]
		if id not in links[next]:
			links[next].append(id)

size = int(sqrt(len(links)))
map = [[0 for _ in range(size)] for _ in range(size)]
used = links

def remove_link(id1, id2):
	# print("Removed", id1, "<->", id2)
	for index, next in enumerate(used[id1]):
		if next == id2:
			used[id1].pop(index)
	for index, next in enumerate(used[id2]):
		if next == id1:
			used[id2].pop(index)

def define_value(i, j, value):
	map[j][i] = value
	# print(i, j, "->", value)
	if j > 0:
		remove_link(map[j - 1][i], value)
	if i > 0:
		remove_link(map[j][i - 1], value)

def find_commun(id1, id2):
	for next in used[id1]:
		if next in used[id2]:
			return next
	return None

def conplete_map(order, skip):
	global map, used
	map = [[0 for _ in range(size)] for _ in range(size)]
	used = copy.deepcopy(links)

	for id in links:
		if len(links[id]) == 2:
			if skip == 0:
				map[0][0] = id
				break
			skip -= 1
	
	if order:
		define_value(0, 1, used[id][0])
		define_value(1, 0, used[id][0])
	else:
		define_value(1, 0, used[id][0])
		define_value(0, 1, used[id][0])

	j = 1
	for i in range(1, size):
		up = map[j-1][i]
		left = map[j][i-1]
		commun = find_commun(up, left)
		define_value(i, j, commun)
		if len(used[up]) == 1:
			define_value(i+1, j-1, used[up][0])
		if len(used[left]) == 1:
			define_value(i-1, j+1, used[left][0])
	define_value(size - 1, 2, used[map[1][size - 1]][0])

	for j in range(3, size):
		for i in range(size):
			up = map[j-1][i]
			define_value(i, j, used[up][0])

	(x, y) = (0,0)
	for j in range(size):
		for i in range(size):
			if map[j][i] == "1":
				(x, y) = (47 - i, 30 - j)
				break
	
	def test(i, j, value):
		if not 0 <= j - y < size or not 0 <= i - x < size:
			return False
		if map[j - y][i - x] != value:
			return False
		return True

	if test(29, 59, "2") and test(56, 35, "3"):
		for j in range(size):
			for i in range(size):
				if map[j][i] == "2026":
					print(f"Resutl: {i + x},{j + y}")

for start_corner in range(4):
	for switch_start in range(2):
		conplete_map(switch_start, start_corner)