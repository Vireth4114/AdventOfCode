import useful
from functools import cache

lines = useful.get_lines("11")

lines = {line.split(': ')[0]: line.split(': ')[1].split(' ') for line in lines}

@cache
def dfs(current, goal):
    if current == goal:
        return 1
    total = 0
    for neighbor in lines.get(current, []):
        total += dfs(neighbor, goal)
    return total

print(dfs('svr', 'dac') * dfs('dac', 'fft') * dfs('fft', 'out') + \
      dfs('svr', 'fft') * dfs('fft', 'dac') * dfs('dac', 'out'))