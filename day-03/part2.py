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
        for down in range(rows-row):
            for right in range(1, cols-col): #start 1 so # is not a valid sqaure
                b_row = row + down
                b_col = col + right

                c_row=  row +right 
                c_col= col - down

                d_row= b_row + right
                d_col= b_col - down
                
                if c_col < 0 or d_row >= rows:
                    continue

                if(
                    grid[b_row][b_col] == "#"
                    and grid[c_row][c_col] == "#"
                    and grid[d_row][d_col] == "#"
                ):
                    total += 1


print(total)


# | Point | Desmos `(x, y)` | Python `(ligne, colonne)` | Relation en Python              |
# |-------|-----------------|---------------------------|---------------------------------|
# | A     | `(1, 0)`        | `(0, 1)`                  | `(row, col)`                    |
# | B     | `(3, -1)`       | `(1, 3)`                  | `(row + down, col + right)`     |
# | C     | `(0, -2)`       | `(2, 0)`                  | `(row + right, col - down)`     |
# | D     | `(2, -3)`       | `(3, 2)`                  | `(b_row + right, b_col - down)` |