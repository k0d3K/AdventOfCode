with open("input.txt") as file:
	lines = file.readlines()

##       start     end    nb of input that can reach that range
ranges = [(-10**20, 10**20, 1)]

def new_possible_range(ranges, start, end, condition):
	if start > end:
		return
	if not condition:
		ranges.append((start, end, count))
	elif arg[3] == '+':
		diff = int(arg[4])
		ranges.append((start + diff, end + diff, count))
	else:
		diff = int(arg[2])
		ranges.append((diff - end, diff - start, count))

for line in lines:
	arg = line.strip().split()
	new_ranges = []
	for start, end, count in ranges:
		if len(arg) == 5:
			new_possible_range(new_ranges, start, end, True)
		else:
			compared_number = int(arg[8])
			if arg[7] == '<':
				new_possible_range(new_ranges, start, min(end, compared_number - 1), True)
				new_possible_range(new_ranges, max(start, compared_number), end, False)
			else:
				new_possible_range(new_ranges, max(start, compared_number + 1), end, True)
				new_possible_range(new_ranges, start, min(end, compared_number), False)

	# where new_ranges overlap, add their counts together
	cuts = set()
	for start, end, count in new_ranges:
		cuts.add(start)
		cuts.add(end + 1)
	cuts = sorted(cuts)

	ranges = []
	for i in range(len(cuts) - 1):
		last_cut = cuts[i]
		next_cut = cuts[i + 1] - 1
		total = 0
		for start, end, count in new_ranges:
			if start <= last_cut and next_cut <= end:
				total += count
		if total > 0:
			ranges.append((last_cut, next_cut, total))

for start, end, count in ranges:
	if start <= 2026 <= end:
		print(count)
