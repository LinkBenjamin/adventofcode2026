from collections import Counter

FILE = "testdata.txt"

def load_data():
    with open(FILE, 'r', encoding='utf-8') as f:
        return f.read()

def get_distance(x, y):
    path = "roygbvroygbv"
    start = path.index(x)
    print(start)
    end = path.index(y, start + 1)
    return end - start

def get_farthest(x, y):
    path = "roygbv"

    if x in y:
        return x

    idx = path.find(x)

    far = idx-1
    while path[far] not in y:
        far -= 1
    return path[far]

data = load_data()

current = 'r'
distance = 0
for c in data:
    distance += get_distance(current, c)
    current = c

counted = Counter(data)

new_distance = 0
current = 'r'
while len(counted) > 0:
    n_char = get_farthest(current, counted)
    d = get_distance(current,n_char)
    current = n_char
    dx = d + (6 * (counted[n_char]-1))
    new_distance += dx
    counted.pop(n_char)

print(distance)
print("\n\n")
print(new_distance)
