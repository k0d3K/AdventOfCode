with open("input.txt", mode="r") as file:
	lines = [line.strip() for line in file if line.strip()]

class Sentence:
	def __init__(self, name: str):
		self.name = name
		self.ttype = 0
		self.info = ("", "")
		self.landmark = ""

stack = []

for line in lines:
	elements = line.split(" ")
	sentence = Sentence(elements[0])
	if "at" in line:
		sentence.ttype = 0
		pos = elements[3].split(",")
		sentence.info = (pos[0], pos[1])
	elif "from" in line:
		sentence.ttype = 1
		pos = elements[2].split(",")
		sentence.info = (pos[0], pos[1])
		sentence.landmark = elements[4]
	else:
		sentence.ttype = 2
		sentence.info = (elements[3], elements[5])
	stack.append(sentence)

positions = {}
skips = 0
while stack:
	found = False
	sentence = stack.pop(0)
	if sentence.ttype == 0:
		positions[sentence.name] = (int(sentence.info[0]),int(sentence.info[1]))
		found = True
	elif sentence.ttype == 2:
		if sentence.info[0] in positions and sentence.info[1] in positions:
			a = positions[sentence.info[0]]
			b = positions[sentence.info[1]]
			positions[sentence.name] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2,)
			found = True
		else:
			stack.append(sentence)
	if sentence.ttype == 1:
		if sentence.landmark in positions:
			landmark = positions[sentence.landmark]
			positions[sentence.name] = (landmark[0] + int(sentence.info[0]), landmark[1] + int(sentence.info[1]))
			found = True
		else:
			stack.append(sentence)
	if found:
		skips = 0
	else:
		skips += 1
		if skips == len(stack):
			break

result = positions['SHOVEL']
print(f"SHOVEL is in {result[0]},{result[1]}")
