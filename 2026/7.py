import useful
import numpy as np


lines = useful.get_lines("7")

points = set()
points_row = dict()

xs = np.zeros(len(lines), dtype=int)
ys = np.zeros(len(lines), dtype=int)

def set_point_col(col, point, value):
    if point not in points_row:
        points_row[point] = np.zeros(len(lines), dtype=int)
    points_row[point][col] = value

for i, line in enumerate(lines):
    if "between" in line:
        point, _, _, pointA, _, pointB = line.split(' ')
        set_point_col(i, point, -2)
        set_point_col(i, pointA, 1)
        set_point_col(i, pointB, 1)
    if "from" in line:
        x, y = useful.get_numbers(line)
        point = line.split(' ')[0]
        initial_coord = line.split(' ')[-1]
        set_point_col(i, point, 1)
        set_point_col(i, initial_coord, -1)
        xs[i] = x
        ys[i] = y
        
    if "at" in line:
        point = line.split(' ')[0]
        x, y = useful.get_numbers(line)
        set_point_col(i, point, 1)
        xs[i] = x
        ys[i] = y

sorted_points = list(sorted(points_row.keys()))
sorted_points_row = [r[1] for r in sorted(points_row.items(), key=lambda x: x[0])]

SHOVEL_index = sorted_points.index('SHOVEL')
X_index = sorted_points.index('X')

A = np.linalg.lstsq(np.column_stack(sorted_points_row), np.column_stack((xs, ys)), rcond=None)[0]

print(','.join(map(str, map(round, A[SHOVEL_index]))))
print(','.join(map(str, map(round, A[X_index]))))