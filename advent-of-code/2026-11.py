# Part 1
acc = 2026
with open("advent-of-code/data/11-input.txt", "r") as file:
    for line in file.readlines():
        curr_line = line[:-1]
        print(curr_line)
        if "if" in curr_line:
            curr_line += " else acc"
            print("we did this")
        print(curr_line)
        exec(curr_line.strip())

print(acc)
