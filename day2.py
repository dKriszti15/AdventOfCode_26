waypoints = 'roygbv' #...
arr = {}

arr['r'] = 0
arr['o'] = 1
arr['y'] = 2
arr['g'] = 3
arr['b'] = 4
arr['v'] = 5

program = ''

res = 0

# byvryooror
# 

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
