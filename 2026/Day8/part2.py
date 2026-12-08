from math import sqrt, floor

seed = "mjncshkq"
start = 100000000001405
password_length = 16

seed_length = len(seed)

def find_password_char(wanted_position):
	if wanted_position < seed_length:
		return seed[wanted_position]
	distance_past_seed = wanted_position - seed_length
	block_number =  floor((1 + sqrt(1 + 8 * distance_past_seed)) / 2)
	block_start = seed_length + block_number * (block_number - 1) // 2
	offset_in_block = wanted_position - block_start
	copied_from = 2 * block_number - 2 - offset_in_block
	return find_password_char(copied_from)

wated_position = start - 1
password = ""
for i in range(password_length):
	password += find_password_char(wated_position + i)

print(password)
