from collections import deque

with open("input.txt") as file:
	content = file.read()

maps = [
	[list(row.strip()) for row in region.splitlines() if row.strip()]
	for region in content.strip().split('\n\n')
]

"""Bruteforce BFS: Works but way too long..."""
def shortest_broadcast(grid, starts, ends, size):
	directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
	start_state = tuple(starts)
	queue = deque([(start_state, 0)])
	visited = {start_state}

	def are_all_arrived(positions, ends):
		arrived = 0
		for pos in positions:
			if pos in ends:
				arrived += 1
		return arrived == len(ends)

	while queue:
		positions, steps = queue.popleft()
		if are_all_arrived(positions, ends):
			return steps
		for dx, dy in directions:
			new = []
			for (x, y) in positions:
				nx, ny = x + dx, y + dy
				if 0 <= nx < size[0] and 0 <= ny < size[1] and grid[ny][nx] != '#':
					new.append((nx, ny))
				else:
					new.append((x, y))
			new = tuple(new)
			if new not in visited:
				visited.add(new)
				queue.append((new, steps + 1))
	return -1

import heapq
from collections import deque

"""A* like: much better"""
def shortest_broadcast_astar(grid, starts, ends, size):
	width, height = size
	directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

	walkable = [ (x, y) for y in range(height) for x in range(width) if grid[y][x] != '#']
	cell_id = {position: i for i, position in enumerate(walkable)}
	nb_walkable = len(walkable)

	robot_count = len(starts)

	# Calculate all movements possibles
	move = [[0] * nb_walkable for _ in range(4)]
	for cell, (x, y) in enumerate(walkable):
		for dirrection, (dx, dy) in enumerate(directions):
			nx, ny = x + dx, y + dy
			if grid[ny][nx] != '#':
				move[dirrection][cell] = cell_id[(nx, ny)]
			else:
				move[dirrection][cell] = cell

	# Calculate a state number representing the actual position of all robots
	start_cells = [cell_id[position] for position in starts]
	goal_cells = [cell_id[position] for position in ends]

	powers = [1]
	for _ in range(robot_count - 1):
		powers.append(powers[-1] * nb_walkable)

	def encode(cells):
		state = 0
		for i, c in enumerate(cells):
			state += c * powers[i]
		return state

	def decode(state):
		cells = []
		for _ in range(robot_count):
			cells.append(state % nb_walkable)
			state //= nb_walkable
		return cells

	start_state = encode(start_cells)
	goal_state = encode(goal_cells)

	# Define all neighbors
	neighbors = [[] for _ in range(nb_walkable)]
	for cell in range(nb_walkable):
		for direction in range(4):
			neighbor = move[direction][cell]
			if neighbor != cell:
				neighbors[cell].append(neighbor)

	INF = 10 ** 9
	distance_cache = {}

	def distances_from(shelter_cell):
		"""BFS distances from shelter_cell to every walkable cell"""
		if shelter_cell in distance_cache:
			return distance_cache[shelter_cell]

		dist = [INF] * nb_walkable
		dist[shelter_cell] = 0
		queue = deque([shelter_cell])

		while queue:
			cell = queue.popleft()
			next_distance = dist[cell] + 1
			for neighbor in neighbors[cell]:
				if dist[neighbor] == INF:
					dist[neighbor] = next_distance
					queue.append(neighbor)

		distance_cache[shelter_cell] = dist
		return dist

	distance_maps = [distances_from(shelter) for shelter in goal_cells]

	def maximum_cost(cells):
		worst = 0
		for index, cell in enumerate(cells):
			dist = distance_maps[index][cell]
			if dist > worst:
				worst = dist
		return worst

	heap = [(maximum_cost(start_cells), 0, start_state)]
	best_cost = {start_state: 0}
	closed = set()

	while heap:
		_, gain_cost, state = heapq.heappop(heap)
		cost = -gain_cost
		if state in closed:
			continue
		if state == goal_state:
			return cost
		closed.add(state)
		cells = decode(state)
		next_cost = cost + 1
		for d in range(4):
			next_cells = [move[d][c] for c in cells]
			next_state = encode(next_cells)
			if next_state in closed:
				continue
			if next_cost < best_cost.get(next_state, INF):
				best_cost[next_state] = next_cost
				estimatated_total_cost = next_cost + maximum_cost(next_cells)
				heapq.heappush(heap, (estimatated_total_cost, -next_cost, next_state))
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
	shortest = shortest_broadcast_astar(map, starts, ends, size)
	if shortest > 0:
		print(shortest)
		result *= shortest

print(result)
