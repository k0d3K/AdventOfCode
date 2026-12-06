with open("input.txt", mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

ids = []
links = []

for line in lines:
	id, c = line.split("-")
	ids.append(id)
	links.append(c.split(","))

for index, id in enumerate(list(ids)):
	for next in links[index]:
		if next not in ids:
			ids.append(next)
			links.append([id])
		next_index = ids.index(next)
		if id not in links[next_index]:
			links[next_index].append(id)

def find_border(start_index):
	q = [(start_index, 0)]
	head = 0
	seen = {ids[start_index]}
	while head < len(q):
		index, dist = q[head]
		head += 1
		if len(links[index]) < 4:
			return dist
		for next in links[index]:
			if next not in seen:
				seen.add(next)
				q.append((ids.index(next), dist + 1))
	return -1

longest_dist = -1
center = None
for index, node_id in enumerate(ids):
	distance_to_closest_border = find_border(index)
	if distance_to_closest_border > longest_dist:
		longest_dist = distance_to_closest_border
		center = node_id

print(center)
