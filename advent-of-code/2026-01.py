from collections import Counter

with open("advent-of-code/data/01-input.txt", "r") as file:
    # This yields strings with \n included
    counts = Counter(file.readlines())

# Part 1
a, b, c = counts.most_common(3)
a, b, c = int(a[0][:-1]), int(b[0][:-1]), int(c[0][:-1])
print(a*b*c)

# Part 2
least_common = counts.most_common()[::-1]
a, b, c, *_ = least_common

print(a, b, c)
a, b, c = int(a[0][:-1]), int(b[0][:-1]), int(c[0][:-1])
print(a*b*c)
