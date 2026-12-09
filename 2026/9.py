import useful
from copy import deepcopy

grid = useful.get_list_lines("9")

def sub_pair(pair1, pair2):
    return (pair1[0] - pair2[0], pair1[1] - pair2[1])

def get_replacement(neighbors):
    if neighbors == {(1, 0), (0, 1)}:
        return 'F'
    if neighbors == {(-1, 0), (0, 1)}:
        return 'L'
    if neighbors == {(1, 0), (0, -1)}:
        return '7'
    if neighbors == {(-1, 0), (0, -1)}:
        return 'J'
    if neighbors == {(1, 0), (-1, 0)}:
        return '|'
    if neighbors == {(0, 1), (0, -1)}:
        return '-'
    return '.'

def get_valid_for_neighbor(neighbor):
    res = {'.'}
    match neighbor:
        case (0, 1):
            res.update({'7', '-', 'J'})
        case (0, -1):
            res.update({'F', '-', 'L'})
        case (-1, 0):
            res.update({'F', '|', '7'})
        case (1, 0):
            res.update({'L', '|', 'J'})
    return res

continue_loop = True
while continue_loop:
    continue_loop = False
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] != '.': continue
            valid_neighbors = {sub_pair(k, (r, c))
                for k, v in useful.get_neighbors(grid, r, c).items()
                if v in get_valid_for_neighbor(sub_pair(k, (r, c)))}
            if len(valid_neighbors) == 2:
                grid[r][c] = get_replacement(valid_neighbors)
                continue_loop = True

            known_neighbors = {sub_pair(k, (r, c))
                for k, v in useful.get_neighbors(grid, r, c).items()
                if v in get_valid_for_neighbor(sub_pair(k, (r, c))) and v != '.'}
            if len(known_neighbors) == 2:
                grid[r][c] = get_replacement(known_neighbors)
                continue_loop = True

def get_print_time(letter):
    match letter:
        case '|': return 2
        case '-': return 3
        case 'F': return 5
        case '7': return 7
        case 'L': return 11
        case 'J': return 13
        case _: return 0

res = 0
for r in range(len(grid)):
    for c in range(len(grid[0])):
        res += get_print_time(grid[r][c]) * (1 + r + c*1000)

print(res)