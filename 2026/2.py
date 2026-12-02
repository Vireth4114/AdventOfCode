import useful
from collections import Counter

program, = useful.get_list_lines("2")

value = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def get_score(program):
    res = 0
    for letter in program:
        delta = (value[letter] - res) % 6
        if delta == 0: delta = 6
        res += delta
    return res

print(get_score(program))

print(get_score(
    [l for l in program if l == 'r'] +
    [l for l in program if l == 'v'] +
    [l for l in program if l == 'b'] +
    [l for l in program if l == 'g'] +
    [l for l in program if l == 'y'] +
    [l for l in program if l == 'o']
))

