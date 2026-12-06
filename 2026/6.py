import useful
from collections import defaultdict
from math import sqrt

lines = useful.get_lines("6")

neighbors = defaultdict(set)

for line in lines:
    src, dest = line.split('-')
    destinations = dest.split(',')
    neighbors[src].update(destinations)
    for point in destinations:
        neighbors[point].add(src)

size = sqrt(len(neighbors))

distances = {k: 0 for k, v in neighbors.items() if len(v) < 4}

smol_border = {i for point in distances.keys() for i in neighbors[point] if i not in distances.keys()}
i = 1
while smol_border:
    distances.update({k: i for k in smol_border})
    smol_border = {i for point in distances.keys() for i in neighbors[point] if i not in distances.keys()}
    i += 1

coordinates = dict()

all_points = neighbors.copy()
border_points = {k for k, v in all_points.items() if len(v) < 4}

corners = [k for k, v in all_points.items() if len(v) == 2]
first_corner = corners[0]
coordinates[first_corner] = (0, 0)
i = 1
edge = [p for p in all_points[first_corner] if p in border_points and p not in coordinates][0]
coordinates[edge] = (0, i)
while edge not in corners:
    i += 1
    edge, = [p for p in all_points[edge] if p in border_points and p not in coordinates]
    coordinates[edge] = (0, i)

i = 1
edge = [p for p in all_points[edge] if p in border_points and p not in coordinates][0]
coordinates[edge] = (i, 40)
while edge not in corners:
    i += 1
    edge, = [p for p in all_points[edge] if p in border_points and p not in coordinates]
    coordinates[edge] = (i, 40)

i = 39
edge = [p for p in all_points[edge] if p in border_points and p not in coordinates][0]
coordinates[edge] = (40, i)
while edge not in corners:
    i -= 1
    edge, = [p for p in all_points[edge] if p in border_points and p not in coordinates]
    coordinates[edge] = (40, i)

i = 39
edge = [p for p in all_points[edge] if p in border_points and p not in coordinates][0]
coordinates[edge] = (i, 0)
while edge not in corners:
    i -= 1
    edge = [p for p in all_points[edge] if p in border_points and p not in coordinates]
    if not edge:
        break
    edge, = edge
    coordinates[edge] = (i, 0)

def get_close_coordinates(coord, min_val, max_val):
    if coord[0] == min_val:
        return (min_val + 1, coord[1])
    if coord[1] == min_val:
        return (coord[0], min_val + 1)
    if coord[0] == max_val:
        return (max_val - 1, coord[1])
    if coord[1] == max_val:
        return (coord[0], max_val - 1)

n = 0

while n != 20:
    for point in border_points:
        if point in corners: continue
        close_points = [p for p in all_points[point] if p not in coordinates]
        if not close_points: continue
        close_point, = close_points
        coordinates[close_point] = get_close_coordinates(coordinates[point], n, 40 - n)
    
    n += 1
    border_points = {k for k in all_points.keys() if distances[k] == n}

print([k for k, v in coordinates.items() if v == (20, 20)][0])

for point, coord in coordinates.items():
    coordinates[point] = (40 - coord[0], 40 - coord[1])

coord1 = coordinates['1']

trans = (47 - coord1[0], 30 - coord1[1])

for point, coord in coordinates.items():
    coordinates[point] = (trans[0] + coord[0], trans[1] + coord[1])

print(','.join([str(i) for i in coordinates['2026']]))