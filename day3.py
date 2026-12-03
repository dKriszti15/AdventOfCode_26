with open('input1.txt', 'r') as f:
    m = [line.strip() for line in f]

trees = set()
for i in range(len(m)):
    for j in range(len(m[i])):
        if m[i][j] == '#':
            trees.add((i, j))

tree_list = list(trees)
squares = set()

for first in range(len(tree_list)):
    for second in range(first + 1, len(tree_list)):
        r1, c1 = tree_list[first]
        r2, c2 = tree_list[second]
        dr = r2 - r1
        dc = c2 - c1

        for rotated_dr, rotated_dc in ((-dc, dr), (dc, -dr)):
            corner3 = (r1 + rotated_dr, c1 + rotated_dc)
            corner4 = (r2 + rotated_dr, c2 + rotated_dc)

            if corner3 in trees and corner4 in trees:
                square = tuple(sorted((
                    (r1, c1),
                    (r2, c2),
                    corner3,
                    corner4,
                )))
                squares.add(square)

print(len(squares))
