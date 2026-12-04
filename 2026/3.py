import useful

lines = useful.get_list_lines("3")

n = len(lines)

trees = {(i, j) for i in range(n) for j in range(n) if lines[i][j] == "#"}

squares = set()

silver = 0
gold = 0
print(trees)
for (i, j) in trees:
    for (i2, j2) in trees:
        if (i, j) == (i2, j2): continue
        k, l = i2 - i, j2 - j
        if k < 0 or l < 0: continue
        if (i+l, j-k) in trees and (i+k+l, j+l-k) in trees and \
            frozenset({(i, j), (i2, j2), (i+l, j-k), (i+k+l, j+l-k)}) not in squares:
            squares.add(frozenset({(i, j), (i2, j2), (i+l, j-k), (i+k+l, j+l-k)}))
            if l == 0:
                silver += 1
            gold += 1

print(silver)
print(gold)