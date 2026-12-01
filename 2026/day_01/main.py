with open("./input", "r") as file:
    input = [line.strip() for line in file.readlines()]

from collections import Counter
import math

input = list(map(int, sorted(input)))

counts = Counter(input).most_common()


def solver(counts: list) -> int:
    return math.prod(k for k, _ in counts)


# Part 1
print(solver((counts[:3])))

# Part 2
print(solver((counts[-3:])))
