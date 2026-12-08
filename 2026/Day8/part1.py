seed = "mjncshkq"
start = 1405
password_length = 16

n = 1
while len(seed) < start + password_length:
	str = seed[n-1:2*n-1]
	seed += str[::-1]
	n += 1

print(seed[start - 1:start+password_length - 1])
