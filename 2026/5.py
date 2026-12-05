import useful
from itertools import product

line, = useful.get_lines("5")
commands = line.removeprefix('[').removesuffix(']').split('] [')

def apply(string, cmd):
    if len(cmd) == 1:
        if string == "0": res = cmd
        else: res = string + cmd
    if cmd[0] == '*':
        res = str(int(string) * int(cmd[1:]))
    if cmd[0] == '/':
        res = str(int(string) // int(cmd[1:]))
    if cmd == 'oct':
        res = oct(int(string))[2:]
    if cmd == 'bksp':
        res = string[:-1] or "0"
    if '->' in cmd:
        res = string.replace(cmd[0], cmd[3])
    
    if len(res) > 4:
        return string
    else:
        return res

res = range(10000)
for _ in range(10):
    res2 = set()
    for i in res:
        for cmd in commands:
            string = apply(str(i), cmd)
            if string != str(i) and int(string) in res:
                res2.add(int(string))
    res = res2.copy()

print(sum(res2))