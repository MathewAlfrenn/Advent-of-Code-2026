from pathlib import Path

grid = Path(__file__).with_name("input.txt").read_text().splitlines()

rows = len(grid)
cols = len(grid[0])
total = 0

for row in range(rows):
    for col in range(cols):
        if grid[row][col] != "#":
            continue   #left up side is unvalid

        #left up side is valid
        max_side = min(rows - 1 - row, cols - 1 - col) #check the max length of square (compare top left with bot right)

        for side in range(1, max_side + 1): #check each possible square inside/between left up and bot right(maxsize)
            bottom = row + side
            right = col + side

            if (
                grid[row][right] == "#"
                and grid[bottom][col] == "#"
                and grid[bottom][right] == "#"
            ):
                total += 1

print(total)