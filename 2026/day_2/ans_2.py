
from collections import Counter

distance = 0

track = 'roygbv'  # Repeating pattern
program = ''

with open('input.txt') as file:
    program = file.read().strip()

remaining = Counter(program)

i = 0

while sum(remaining.values()) > 0:
    best_color = None
    best_distance = -1

    for color in remaining:
        if remaining[color] == 0:
            continue

        steps = 1
        while track[(i + steps) % 6] != color:
            steps += 1

        if steps > best_distance:
            best_distance = steps
            best_color = color

    i += best_distance
    distance += best_distance
    remaining[best_color] -= 1

print(distance)

from collections import Counter

distance = 0

track = 'roygbv'  # Repeating pattern
program = ''

with open('input.txt') as file:
    program = file.read().strip()

remaining = Counter(program)

i = 0

while sum(remaining.values()) > 0:
    best_color = None
    best_distance = -1

    for color in remaining:
        if remaining[color] == 0:
            continue

        steps = 1
        while track[(i + steps) % 6] != color:
            steps += 1

        if steps > best_distance:
            best_distance = steps
            best_color = color

    i += best_distance
    distance += best_distance
    remaining[best_color] -= 1

print(distance)

