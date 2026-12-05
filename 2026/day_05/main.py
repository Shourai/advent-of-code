with open("./testinput", "r") as file:
    lines = file.read().replace("[", "").replace("]", "").split()


from itertools import product

combos = list(product(lines, repeat=3))
combos += list(product(lines, repeat=2))
combos += list(product(lines, repeat=1))


def convert_to_octal(num: int) -> str:
    return oct(num).lstrip("0o")


# valid_combos = [("0->5", "3")]

output = set()
for combo in combos:
    val = "0"
    for i in combo:
        if i.isdigit():
            if val == "0":
                val = i
            else:
                val += i
                val = str(eval(val))
        elif "*" in i:
            if val == "":
                continue
            val += i
            val = str(eval(val))
        elif "/" in i:
            if val == "":
                continue
            val += "/" + i
            val = str(eval(val))
        elif "bksp" in i:
            if val == "":
                continue
            val = str(eval(val))[:-1]
        elif "->" in i:
            if val == "":
                continue
            val = str(eval(val)).replace(i[0], i[-1])
        elif "oct" in i:
            if val == "":
                continue
            val = convert_to_octal(int(eval(val)))
    if val != "":
        output.add(eval(val))

print(sum(output))
