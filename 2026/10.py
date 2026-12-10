import useful

lines = useful.get_lines_pure("10")

boards = [[list(j) for j in i.splitlines()] for i in lines.split('\n\n')]

res = 1
for board in boards:
    board_res = 0
    robots = set()
    shelters = set()
    for r, row in enumerate(board):
        for c, val in enumerate(row):
            if val == '@':
                robots.add((r, c))
            if val == 'S':
                shelters.add((r, c))
    for robot in robots:
        distances, _ = useful.dijkstra(
            lambda x: {n: 1 for n in useful.get_neighbors(board, *x) if board[n[0]][n[1]] != '#'},
            robot
        )
        distance, = [v for k, v in distances.items() if k in shelters]
        board_res += distance
    res *= board_res
print(res)