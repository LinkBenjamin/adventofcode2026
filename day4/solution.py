"""Find the minimum barcode repetition steps for the input data."""


def validate(b, size):
    """Return whether barcode values agree for the given repetition size."""
    base = [None] * size
    for i,c in enumerate(b):
        if c == "?":
            continue
        i %= size
        if base[i] is None:
            base[i] = c
        elif base[i] != c:
            return False
    return True

def min_steps(b):
    for i in range(1, len(b) + 1):
        if validate(b, i):
            return i
    return len(b)


FILE = "testdata.txt"

data = []
data2 = ""
with open(FILE, 'r', encoding='utf-8') as f:
    data = f.read().strip().split()

steps = 0

for barcode in data:
    data2 += barcode
    s = min_steps(barcode)
    steps += s

print(steps)

print(min_steps(data2))
