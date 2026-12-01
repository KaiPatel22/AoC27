import sys

def solutionPart1(lines):
    hashmap = {}
    multiple = 1
    for line in lines:
        hashmap[line] = hashmap.get(line, 0) + 1
    top3 = sorted(hashmap.items(), key=lambda kv: kv[1], reverse=True)[:3]
    for line, _ in top3:
        multiple *= int(line)
    print(multiple)

def solutionPart2(lines):
    hashmap = {}
    multiple = 1
    for line in lines:
        hashmap[line] = hashmap.get(line, 0) + 1
    bottom3 = sorted(hashmap.items(), key=lambda kv: kv[1])[:3]
    for line, _ in bottom3:
        multiple *= int(line)
    print(multiple)


if __name__ == "__main__":
    path = sys.argv[1]
    with open(path) as f:
        lines = [line.strip() for line in f]
    solutionPart1(lines)
    solutionPart2(lines)
