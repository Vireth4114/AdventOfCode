import useful

lines = useful.get_list_lines("3")

n = len(lines)

silver = 0
gold = 0

for i in range(n):
    for j in range(n):
        for k in range(1, n - j):
            for l in range(min(n - (i + k), j + 1)):
                if "#" == lines[i][j] == lines[i+l][j+k] == lines[i+k][j-l] == lines[i+k+l][j+k-l]:
                    if l == 0:
                        silver += 1
                    gold += 1

print(silver)
print(gold)