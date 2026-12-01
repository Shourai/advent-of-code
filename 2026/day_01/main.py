with open("./input", "r") as file:
    input = [line.strip() for line in file.readlines()]

from collections import Counter

input = list(map(int, sorted(input)))


def solver(counts: dict):
    counter = 0
    output = 1
    for key in counts.keys():
        if counter > 2:
            break
        output *= key
        counter += 1

    print(output)


class Part1:
    counts = dict(Counter(input).most_common())
    solver(counts)


class Part2:
    counts = dict(Counter(input).most_common()[::-1])
    solver(counts)


Part1()
Part2()
