from pathlib import Path

program = Path(__file__).with_name("input.txt").read_text().strip()

colors = "roygbv"
current = 0  # robot start on r which is index 0
total = 0

for color in program:
    target = colors.index(color) #get the position
    distance = target - current

    if distance <= 0:
        distance += len(colors) #if negative, wrap around the circle

    total += distance
    current = target

print(total)