with open("day03.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

total_rows = len(grid)
total_cols = len(grid[0])
square_count = 0

# part 1

for row in range(total_rows):
    for col in range(total_cols):
        if grid[row][col] == "#":
            size = 1
            while row + size < total_rows and col + size < total_cols:
                bottom_left = grid[row + size][col] == "#"
                top_right = grid[row][col + size] == "#"
                bottom_right = grid[row + size][col + size] == "#"

                if bottom_left and top_right and bottom_right:
                    square_count += 1

                size += 1

print(square_count)