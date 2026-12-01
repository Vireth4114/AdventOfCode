import useful
from collections import Counter
from math import prod

counter = Counter([int(line) for line in useful.get_lines("1")])

count = counter.most_common()

print(prod([value for value, _ in count[:3]]))
print(prod([value for value, _ in count[-3:]]))

