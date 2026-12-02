from collections import Counter
from pathlib import Path

with Path(__file__).with_name("input.txt").open() as file:
    numbers = [int(line) for line in file if line.strip()]

counts = Counter(numbers)
top_three = counts.most_common()[-3:]

answer = 1
for number, frequency in top_three:
    answer = answer * number

print(answer) #top 3 least common numbers