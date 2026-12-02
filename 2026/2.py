import useful
from collections import Counter

program, = useful.get_list_lines("2")

def get_mod6(letter):
    match letter:
        case 'r':
            return 0
        case 'o':
            return 1
        case 'y':
            return 2
        case 'g':
            return 3
        case 'b':
            return 4
        case 'v':
            return 5

def get_score(program):
    res = 0
    for letter in program:
        delta = (get_mod6(letter) - res) % 6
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

