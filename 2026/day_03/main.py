from itertools import combinations

with open("./testinput", "r") as file:
    input = [line.strip() for line in file.readlines()]


# Find row with two trees
tree_coords = set()

for x in range(len(input[0])):
    for y in range(len(input)):
        if input[x][y] == "#":
            tree_coords.add((x, y))


class Part1:
    def count_squares(self):
        count = 0
        for (x1, y1), (x2, y2) in combinations(tree_coords, 2):
            dx = abs(x1 - x2)
            dy = abs(y1 - y2)

            if dx == dy:
                if (x1, y2) in tree_coords and (x2, y1) in tree_coords:
                    count += 1

        return count // 2


print(Part1().count_squares())


class Part2:
    def count_squares(self):
        count = 0
        for (x1, y1), (x2, y2) in combinations(tree_coords, 2):
            dx = x2 - x1
            dy = y2 - y1

            p3 = (x1 - dy, y1 + dx)
            p3x, p3y = p3

            # p4 = (x2 - dy, y2 + dx)
            p4 = (p3x + dx, p3y + dy)

            if p3 in tree_coords and p4 in tree_coords:
                count += 1


        return count // 2

print(Part2().count_squares())
