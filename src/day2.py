count = 0
pos = 0
loop = ["r", "o", "y", "g", "b", "v"]

def solutionPart1(char):
    global count, pos
    while True:
        pos += 1
        if pos >= len(loop):
            pos = 0
        count += 1
        if loop[pos] == char:
            break


if __name__ == "__main__":
    with open("data/day2.txt") as f:
       for char in f.read().strip():
           solutionPart1(char)
    print(count)
