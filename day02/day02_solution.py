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

# part 2

traveled_distance = 0
current_position = 0

remaining = {}
for color in puzzle_input:
    remaining[color] = remaining.get(color, 0) + 1

for _ in range(len(puzzle_input)):
    best_color = None
    best_distance = 0

    for color, count in remaining.items():
        if count > 0:
            temp_position = current_position
            distance = 0
            if color == repeating_pattern[temp_position]:
                distance = 6
            else:
                while repeating_pattern[temp_position] != color:
                    temp_position = (temp_position + 1) % 6
                    distance += 1
            if distance > best_distance:
                best_distance = distance
                best_color = color

    traveled_distance += best_distance
    remaining[best_color] -= 1

    while repeating_pattern[current_position] != best_color:
        current_position = (current_position + 1) % 6

print(traveled_distance)
