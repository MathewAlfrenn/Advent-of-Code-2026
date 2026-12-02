from pathlib import Path

program = Path(__file__).with_name("input.txt").read_text().strip()

colors = "roygbv"
remaining = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
# {color: 0 for color in colors}
for color in program:
    remaining[color] += 1

current = 0 # robot start on r which is index 0
total = 0

for _ in program:
    for distance in range(6,0,-1):
        target = (current+distance) % 6
        target_color = colors[target]
        if remaining[target_color] > 0:
            total += distance
            current = target
            remaining[target_color] -= 1
            break


print(total)