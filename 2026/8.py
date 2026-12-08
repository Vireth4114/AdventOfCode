from math import sqrt
import useful

lines = useful.get_lines("8")

seed = lines[0].split(' ')[-1]
start, = useful.get_numbers(lines[1])
start -= 1
start += 100000000000000
length, = useful.get_numbers(lines[2])

def get_origin(num):
    if num < len(seed): return seed[num]
    n = int((sqrt(1 + 8*(num - len(seed))) - 1) // 2)
    start_of_n = len(seed) + n*(n+1)//2
    return get_origin(2*n - (num - start_of_n))

print(''.join(get_origin(i) for i in range(start, start + length)))