with open("./input", "r") as file:
    lines = [line.strip() for line in file.readlines()]


class Part1:
    def solution(self):

        counter = 0
        for input in lines:
            for repeat_len in range(1,len(input)+1):
                is_repeating = True
                memory = repeat_len * ["?"]

                for i in range(len(input)):
                    if input[i] == "?":
                        continue

                    if memory[i % len(memory)] == "?":
                        memory[i % len(memory)] = input[i]
                    
                    elif memory[i % len(memory)] != input[i]:
                        is_repeating = False
                        break


                if is_repeating:
                    counter += repeat_len
                    break

        return counter


print(Part1().solution())

lines = [list("".join(lines))]
print(Part1().solution())
