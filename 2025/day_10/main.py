import re
from itertools import combinations

data: list[tuple[list[int], list[list[int]], list[int]]] = []
with open("input", "r") as file:
    for line in file.readlines():
        if line := line.strip():
            first, remainder = line.split("]", 1)
            lights = [1 if char == "#" else 0 for char in first[1:]]
            remainder, last = remainder.split("{", 1)
            schematics = [
                list(map(int, re.findall(r"\d+", wiring)))
                for wiring in remainder.split(")")
                if wiring.split()
            ]
            rating = list(map(int, re.findall(r"\d+", last)))

            data.append((lights, schematics, rating))

result = 0

for expected_lights, schematics, rating in data:
    num_buttons = len(schematics)
    found_solution = False

    for num_buttons_pressed in range(1, num_buttons + 1):  # 1,2,3,4,5
        for buttons_pressed in combinations(range(0, num_buttons), num_buttons_pressed):
            lights = [0] * len(expected_lights)

            for pressed_button in buttons_pressed:
                for light_to_ignite in schematics[pressed_button]:
                    lights[light_to_ignite] = (lights[light_to_ignite] + 1) % 2

            if expected_lights == lights:
                result += num_buttons_pressed
                found_solution = True
                break

        if found_solution:
            break


print(result)
#  a ,  b,      c,   d,      e,      f
# [3], [1, 3], [2], [2, 3], [0, 2], [0, 1]]
# l0 = (e + f) % 2
# l1 = (b + f) % 2
# l2 = (c + d + e) % 2
# l3 = (a + b + d) % 2

# l0*(e + f) + l1*(b+ f) + l2*(c+d+e) + l3*(a+b+d) = (2n + 1)*(l1 + l2) + (2n)*(l0 + l3)

# (b+f) % 2 == 1 = -> (1+0) == 1
# (c+d+e) % 2 == 1 -> (1+0+0) == 1
# (e + f) % 2 == 0 -> (0 + 0) == 0
# (a+b+d) % 2 == 0 -> (1 + 1 + 0) == 2 % 2 == 0

# [1, 0, 0, 0, 0]
# [0, 1, 0, 0, 0]
# [1, 1, 0, 0, 0]
# [1, 1, 1, 0, 0]
# [1, 1, 1, 1, 0]
# [1, 1, 1, 1, 1]


# a, b, c
#
#
#
# [[0,0,0,0,1,1],
#  [0,1,0,0,0,1],
#  [0,0,1,1,1,0],
#  [1,1,0,1,0,0]]
#
#
# [[0,0,0,1],
#  [0,1,0,1],
#  [0,0,1,0],
#  [0,0,1,1],
#  [1,0,1,0],
#  [1,1,0,0]]
