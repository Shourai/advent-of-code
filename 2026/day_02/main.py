with open("./input", "r") as file:
    input = [line.strip() for line in file.readlines()]

input = input[0]


class Part1:
    def solution(self, input):
        rainbow = ["r", "o", "y", "g", "b", "v"]
        pos_prev = 0
        distance = 0

        for ch in input:
            pos = rainbow.index(ch)

            if pos - pos_prev == 0:
                distance += 6
            elif pos - pos_prev < 0:
                distance += pos - pos_prev + 6
            else:
                distance += pos - pos_prev
            pos_prev = pos

        return distance


print(Part1().solution(input))
# print(Part1().solution("obbvb"))
# print(Part1().solution("roygbv"))
# print(Part1().solution("vbgyor"))
# print(Part1().solution("vvvvvv"))


class Part2:
    def solution(self, input):
        output = []
        # input = list("rybryb")
        # input = list("vrvbvg")
        # input = list("roygbvroygbvroygbv")
        while input:
            if "r" in input:
                idx = input.index("r")
                popped = input.pop(idx)
                output += popped
            elif "v" in input:
                idx = input.index("v")
                popped = input.pop(idx)
                output += popped
            elif "b" in input:
                idx = input.index("b")
                popped = input.pop(idx)
                output += popped
            elif "g" in input:
                idx = input.index("g")
                popped = input.pop(idx)
                output += popped
            elif "y" in input:
                idx = input.index("y")
                popped = input.pop(idx)
                output += popped
            elif "o" in input:
                idx = input.index("o")
                popped = input.pop(idx)
                output += popped

        return Part1().solution("".join(output))


print(Part2().solution(list(input)))
