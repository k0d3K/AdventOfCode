with open("input.txt", mode="r") as file:
	lines = file.readlines()

counts = {}

for line in lines:
	number = int(line)
	if number not in counts:
		counts[number] = 1
	else:
		n = counts.get(number)
		counts[number] = n + 1

top3 = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
top3_numbers = [num for num, count in top3]

print("Top 3: ", top3)
print("Top 3: ", top3_numbers)
print("Result: ", top3_numbers[0] * top3_numbers[1] * top3_numbers[2])