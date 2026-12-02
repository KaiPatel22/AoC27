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


def distance(start, target):
    return (loop.index(target) - start - 1) % len(loop) + 1

def solutionPart2(program):
    remaining = {c: program.count(c) for c in loop}
    position = 0
    total = 0
    for _ in range(len(program)):
        best = max((c for c in loop if remaining[c]), key=lambda c: distance(position, c))
        total += distance(position, best)
        position = loop.index(best)
        remaining[best] -= 1
    return total


if __name__ == "__main__":
    with open("data/day2.txt") as f:
        program = f.read().strip()
    for char in program:
        solutionPart1(char)
    print(count)
    print(solutionPart2(program))
