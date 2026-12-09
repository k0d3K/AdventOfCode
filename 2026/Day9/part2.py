from itertools import combinations

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
with open(filename, mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

grid = [[c for c in line] for line in lines]

heigth = len(grid)
width = len(grid[0])
nb_cell_in_loop = width * heigth - sum(row.count('#') for row in grid)

dirs = [(0, 1), (-1, 0), (0, -1), (1, 0)]
links = {	'|': [dirs[0], dirs[2]],
			'-': [dirs[1], dirs[3]],
			'F': [dirs[0], dirs[3]],
			'7': [dirs[0], dirs[1]],
			'L': [dirs[2], dirs[3]],
			'J': [dirs[2], dirs[1]]}
base = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def are_opposed_dirs(dir, dir2):
	if dir[0] == - dir2[0] and dir[1] == - dir2[1]:
		return True
	return False

def are_connected(dir, tile2):
	if tile2 == '.':
		return True
	if tile2 == '#':
		return False
	for dir2 in links[tile2]:
		if are_opposed_dirs(dir, dir2):
			return True
	return False

def tile_from(ds):
	for tile, link in links.items():
		if set(link) == set(ds):
			return tile

def set_tile(grid, i, j, tile):
	row = grid[j][:]
	row[i] = tile
	grid[j] = row

def around(i, j):
	return [(i + d[0], j + d[1]) for d in dirs
			if 0 <= i + d[0] < width and 0 <= j + d[1] < heigth]

def neighbours(grid, i, j):
	possibilities = []
	defined = []
	for dir in dirs:
		new_pos = (i + dir[0], j + dir[1])
		if not 0 <= new_pos[0] < width or not 0 <= new_pos[1] < heigth:
			continue
		new_tile = grid[new_pos[1]][new_pos[0]]
		if are_connected(dir, new_tile):
			if new_tile != '.':
				defined.append(dir)
			possibilities.append(dir)
	return possibilities, defined

def define_tile(grid, i, j):
	possibilities, defined = neighbours(grid, i, j)
	if len(possibilities) < 2 or len(defined) > 2:
		return None
	if len(defined) == 2:
		set_tile(grid, i, j, tile_from(defined))
		return True
	if len(possibilities) == 2:
		set_tile(grid, i, j, tile_from(possibilities))
		return True
	return False

def check_trace(grid, i, j):
	for dir in links[grid[j][i]]:
		x, y = i + dir[0], j + dir[1]
		if not 0 <= x < width or not 0 <= y < heigth:
			return False
		if not are_connected(dir, grid[y][x]):
			return False
	return True

def propagate(grid, queue):
	while queue:
		i, j = queue.pop()
		tile = grid[j][i]
		if tile == '#':
			continue
		if tile != '.':
			if not check_trace(grid, i, j):
				return False
			continue
		result = define_tile(grid, i, j)
		if result is None:
			return False
		if result:
			queue.extend(around(i, j))
	return True

def no_small_loop(grid):
	parent = list(range(width * heigth))
	size = [1] * (width * heigth)

	def find(x):
		while parent[x] != x:
			parent[x] = parent[parent[x]]
			x = parent[x]
		return x

	for j in range(heigth):
		for i in range(width):
			tile = grid[j][i]
			if tile not in links:
				continue
			for dir in (dirs[0], dirs[3]):
				if dir not in links[tile]:
					continue
				x, y = i + dir[0], j + dir[1]
				if x >= width or y >= heigth or grid[y][x] not in links:
					continue
				a, b = find(j * width + i), find(y * width + x)
				if a == b:
					if size[a] < nb_cell_in_loop:
						return False
				else:
					if size[a] < size[b]:
						a, b = b, a
					parent[b] = a
					size[a] += size[b]
	return True

if not propagate(grid, [(i, j) for j in range(heigth) for i in range(width)]) or not no_small_loop(grid):
	sys.exit("No solution")

# DFS: when stuck, take the first '.' in reading order and try each way to connect it.
stack = [(grid, 0)]
solution = None
while stack:
	cur, pos = stack.pop()
	while pos < width * heigth and cur[pos // width][pos % width] != '.':
		pos += 1
	if pos == width * heigth:
		solution = cur
		break
	i, j = pos % width, pos // width
	possibilities, defined = neighbours(cur, i, j)
	for pair in combinations(possibilities, 2):
		if not all(d in pair for d in defined):
			continue
		new = cur[:]
		set_tile(new, i, j, tile_from(pair))
		if propagate(new, around(i, j)) and no_small_loop(new):
			stack.append((new, pos + 1))

grid = solution

for row in grid:
	print("".join(row))

result = 0
for j in range(heigth):
	for i in range(width):
		tile = grid[j][i]
		if tile not in base:
			continue
		result += base[tile] * (1 + i * 1000 + j)

print("Résult:", result)