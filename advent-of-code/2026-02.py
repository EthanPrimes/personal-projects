from collections import Counter
from itertools import pairwise

with open("advent-of-code/data/02-input.txt", "r") as file:
    program = file.readline().strip()

char_to_num = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def modular(x):
    return 6 if x == 0 else x

# Part 1
step_one = program[0]
steps = (
    char_to_num[step_one]
    + sum([modular((char_to_num[b] - char_to_num[a]) % 6) for a, b in pairwise(program)])
)

print(steps)


# Part 2
# program = "vrvbvg"
# program = "groovyyoyo"
# program = "roygbvroygbvroygbv"

counts = Counter(program)
program = ""
for char in "rvbgyo":
    program += char * counts[char]

print(program)

step_one = program[0]
steps = (
    char_to_num[step_one]
    + sum([modular((char_to_num[b] - char_to_num[a]) % 6) for a, b in pairwise(program)])
)

print(steps)
