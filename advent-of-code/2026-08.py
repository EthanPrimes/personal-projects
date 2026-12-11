# Part 1
seed = "hwsvcdtg"
start = 1510
length = 16

# seed = "abcde"
# start = 60
# length = 8
index = 1

# Building the password up to 1526 characters
while len(seed) < start + length - 1:
    seed = seed + seed[index - 1:2*index-1][::-1]
    index += 1

print(seed[start-1:start+length-1])

# Part 2
