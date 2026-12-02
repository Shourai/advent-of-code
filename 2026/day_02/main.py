with open("./input", "r") as file:
    input = [line.strip() for line in file.readlines()]

input = input[0]


class Part1:
    # input = "roygbv"
    # input = "vbgyor"
    # input = "vvvvvv"
    def solution(self, input):
        rainbow = ["r", "o", "y", "g", "b", "v"]
        rainbow_many = len(input) * rainbow

        pos = 0

        for i in range(len(rainbow_many)):
            if rainbow_many[i] == input[pos]:
                if pos < len(input) - 1:
                    pos += 1
                else:
                    if input[0] == "r":
                        return i + 6
                    else:
                        return i


print(Part1().solution(input))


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
