with open("./input", "r") as file:
    input = [line.strip() for line in file.readlines()]

from collections import Counter
import math

input = list(map(int, sorted(input)))


def solver(counts: dict) -> int:
    return math.prod(list(counts)[:3])


counts = Counter(input).most_common()

# Part 1
print(solver(dict(counts)))

# Part 2
print(solver(dict(counts[::-1])))
