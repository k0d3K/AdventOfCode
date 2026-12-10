from collections import deque
import copy

with open("input.txt") as file:
	content = file.read()

maps = [
	[list(row.strip()) for row in region.splitlines() if row.strip()]
	for region in content.strip().split('\n\n')
]

def shortest_path(grid, start, end, size):
	print("Search form", start, "to", end)
	directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
	queue = deque([(start, 0)])
	visited = set()
	visited.add(start)
	while queue:
		(x, y), steps = queue.popleft()
		if (x, y) == end:
			print("Found", steps, "steps")
			return(steps)
		for dx, dy in directions:
			nx, ny = x + dx, y + dy
			if 0 <= nx < size[0] and 0 <= ny < size[1] and (nx, ny) not in visited and grid[ny][nx] != '#':
				queue.append(((nx, ny), steps + 1))
				visited.add((nx, ny))
	print("Dead end")
	return -1

result = 1
for map in maps:
	nb_instructions = 0
	starts = []
	ends = []
	size = (len(map[0]), len(map))
	for j in range(size[1]):
		for i in range(size[0]):
			if map[j][i] == 'S':
				ends.append((i,j))
			if map[j][i] == '@':
				starts.append((i,j))
	for start, end in zip(starts, ends):
		grid = copy.deepcopy(map)
		shortest = shortest_path(grid, start, end, size)
		if shortest > 0:
			print(shortest)
			nb_instructions += shortest
	print("Region", nb_instructions)
	result *= nb_instructions

print(result)
