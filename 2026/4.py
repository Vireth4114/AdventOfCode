import useful

lines = useful.get_lines("4")
flat_lines = ''.join(lines)

def get_score(barcode):
    for i in range(1, len(barcode)):
        if all(len({barcode[letter] for letter in range(n, len(barcode), i)} - {"?"}) <= 1
                    for n in range(i)):
            return i
    return len(barcode)

print(sum(get_score(barcode) for barcode in lines))
print(get_score(flat_lines))