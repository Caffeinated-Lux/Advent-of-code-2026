with open("day02.txt", "r") as file:
    puzzle_input = str(file.read())

# part 1

repeating_pattern = "roygbv"
traveled_distance = 0
current_position = 0

for target in puzzle_input:
    if target != repeating_pattern[current_position]:
        while repeating_pattern[current_position] != target:
            current_position = (current_position + 1) % 6
            traveled_distance += 1
    else:
        traveled_distance += 6
print(traveled_distance)

