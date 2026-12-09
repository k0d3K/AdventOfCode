with open("input.txt", mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

grid = [[c for c in line.strip()] for line in lines]

heigth = len(grid)
width = len(grid[0])

dirs = [(0, 1), (-1, 0), (0, -1), (1, 0)]
links = {	'|': [dirs[0], dirs[2]],
			'-': [dirs[1], dirs[3]],
			'F': [dirs[0], dirs[3]],
			'7': [dirs[0], dirs[1]],
			'L': [dirs[2], dirs[3]],
			'J': [dirs[2], dirs[1]]}

changed = True

def are_opposed_dirs(dir, dir2):
	if dir[0] == - dir2[0] and dir[1] == - dir2[1]:
		return True
	return False

def find_new_dir(tile, dir):
	link = links[tile]
	if are_opposed_dirs(dir,link[0]):
		return link[1]
	else:
		return link[0]

def are_connected(dir, tile2):
	if tile2 == '.':
		return True
	if tile2 == '#':
		return False
	for dir2 in links[tile2]:
		if are_opposed_dirs(dir, dir2):
			return True
	return False

def define_tile(i, j):
	global changed
	tile = grid[j][i]
	if tile != '.':
		return tile in links
	possibilities = []
	defined = []
	for dir in dirs:
		new_pos = (i + dir[0], j + dir[1])
		if not 0 <= new_pos[0] < width or not 0 <= new_pos[1] < heigth:
			continue
		new_tile = grid[j + dir[1]][i + dir[0]]
		if are_connected(dir, new_tile):
			# print(new_tile, "likable via", dir)
			if new_tile != '.':
				defined.append(dir)
			possibilities.append(dir)
	# print(possibilities)
	if len(defined) == 2:
	for possible_tile, link in links.items():
		if link == defined or link == defined[::-1]:
			grid[j][i] = possible_tile
			# print('Found', possible_tile, 'in', i, j)
			changed = True
			return True
	if len(possibilities) == 2:
		for possible_tile, link in links.items():
			if link == possibilities or link == possibilities[::-1]:
				grid[j][i] = possible_tile
				# print('Found', possible_tile, 'in', i, j)
				changed = True
				return True
	return False

def propagate(i, j, dir, start=None):
	if not 0 <= i < width or not 0 <= j < heigth:
		return
	if start is not None and dir != (0, 0) and (i, j) == start:
		return
	tile = grid[j][i]
	if tile == '#':
		return
	if tile == '.' and not define_tile(i, j):
		return
	tile = grid[j][i]
	# print("Propogation", i, j, tile, dir)
	if dir == (0, 0):
		for next in dirs:
			if not are_opposed_dirs(dir, next):
				propagate(i + next[0], j + next[1], next, start)
		return
	new_dir = find_new_dir(tile, dir)
	new_tile = grid[j + new_dir[1]][i + new_dir[0]]
	if are_connected(new_dir, new_tile):
		propagate(i + new_dir[0], j + new_dir[1], new_dir, start)

while changed:
	changed = False
	for j in range(heigth):
		for i in range(width):
			tile = grid[j][i]
			# print(i, j, tile)
			if tile == '.':
				propagate(i, j, (0, 0), (i, j))
			if tile != '.' and tile != '#':
				for link in links[tile]:
					propagate(i, j, link, (i, j))
			else:
				continue
	print(changed)

for row in grid:
	print("".join(row))

base = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

result = 0
for j in range(heigth):
	for i in range(width):
		tile = grid[j][i]
		if tile not in base:
			continue
		result += base[tile] * (1 + i * 1000 + j)

print("Résult:", result)