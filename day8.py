seed = -1
start = -1
length = -1


with open("input1.txt") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue

        if 'Seed: ' in line:
            seed =line.split('Seed: ')[1]
        elif 'start: ' in line:
            start = int(line.split('start: ')[1])
        else:
            length = int(line.split('length: ')[1])

print(seed, start, length)

i = 0
input = seed

while len(input) < start + length - 1:
    step = i + 1
    input += input[i:i + step][::-1]
    i += 1

print(input[start - 1:start - 1 + length])