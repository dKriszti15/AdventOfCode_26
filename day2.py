waypoints = 'roygbv' #...
arr = {}
brr = {}

arr['r'] = 0
arr['o'] = 1
arr['y'] = 2
arr['g'] = 3
arr['b'] = 4
arr['v'] = 5

brr[0] = 'r'
brr[1] = 'o'
brr[2] = 'y'
brr[3] = 'g'
brr[4] = 'b'
brr[5] = 'v'

program = ''

res = 0

with open("input1.txt") as f:
    for line in f:
        program = line

curr = 0 # r
for next_wp in program:
    target = arr[next_wp]
    dist = (target-curr) % len(waypoints)
    if dist == 0:
        dist = len(waypoints)
    res += dist
    curr = target

print(res)

new_prog = []
ind = 0

crr = {}
for next_wp in program:
    value = next_wp.strip()
    crr[value] = crr.get(value, 0) + 1

while crr.get('r', 0) > 0:
    new_prog.append('r')
    crr['r'] -= 1

for i in range(5,0,-1):
    while crr.get(brr[i], 0) > 0:
        new_prog.append(brr[i])
        crr[brr[i]] -= 1

print(crr)
print(new_prog)

res = 0
curr = 0 # r
for next_wp in new_prog:
    target = arr[next_wp]
    dist = (target-curr) % len(waypoints)
    if dist == 0:
        dist = len(waypoints)
    res += dist
    curr = target

print(res)
