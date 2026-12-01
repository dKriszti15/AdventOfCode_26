arr = {}

with open("input1.txt") as f:
    for line in f:
        value = int(line.strip())
        arr[value] = arr.get(value, 0) + 1

res = 1

for k, v in sorted(arr.items(), key=lambda item: item[1], reverse=True)[:3]:
    res = res * k

print(res)

res = 1

for k, v in sorted(arr.items(), key=lambda item: item[1])[:3]:
    res = res * k

print(res)