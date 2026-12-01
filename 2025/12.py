import useful
from functools import cache
from itertools import chain

lines = useful.get_lines_pure("12").split("\n\n")

presents = tuple()
for glines in lines[:-1]:
    present = tuple()
    for line in glines.splitlines()[1:]:
        present += (tuple([1 if c == '#' else 0 for c in line]),)
    presents += (present,)

presents_90 = tuple()
for present in presents:
    presents_90 += (tuple(zip(*present[::-1])),)

presents_180 = tuple()
for present in presents_90:
    presents_180 += (tuple(zip(*present[::-1])),)

presents_270 = tuple()
for present in presents_180:
    presents_270 += (tuple(zip(*present[::-1])),)

rotations = (presents, presents_90, presents_180, presents_270)

regions = [(tuple(map(int, line.split(': ')[0].split('x'))), line.split(': ')[1].split()) for line in lines[-1].splitlines()]

for idx2, (dims, p_counts) in enumerate(regions[:]):
    presents_in_region = []
    for idx, p_count in enumerate(p_counts):
        for _ in range(int(p_count)):
            presents_in_region.append(idx)
    regions[idx2] = (dims, presents_in_region)

@cache
def get_possible_fit(grid, idx):
    possible_fits = []
    for x in range(len(grid) - 3 + 1):
        for y in range(len(grid[0]) - 3 + 1):
            for idx2, rotation in enumerate(rotations):
                if all(grid[x + i][y + j] + rotation[idx][i][j] <= 1 for i in range(3) for j in range(3)):
                    possible_fits.append((x, y, idx2))
    return possible_fits

@cache
def place_present(grid, idx, x, y, rotation_idx):
    rotation = rotations[rotation_idx][idx]
    grid = [list(row) for row in grid]
    for i in range(3):
        for j in range(3):
            grid[x + i][y + j] += rotation[i][j]
    return tuple(tuple(row) for row in grid)

def place_presents(grid, idx):
    possible_fits = get_possible_fit(grid, idx)
    for x, y, rotation in possible_fits:
        new_grid = place_present(grid, idx, x, y, rotation)
        yield new_grid

def process_region(grid, region_presents, present_idx=0):
    if present_idx >= len(region_presents):
        return True

    idx = region_presents[present_idx]
    for new_grid in place_presents(grid, idx):
        if process_region(new_grid, region_presents, present_idx + 1):
            return True
    return False

print(sum(1 for dim, presents in regions if len(presents) * 9 <= dim[0] * dim[1]))