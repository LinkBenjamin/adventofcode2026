FILE="sample.txt"

def process_line(l):
    r = []
    l2 = l.strip().split('-')
    a=l2[0]
    for b in l2[1].split(','):
        r.append((min(a,b), max(a,b)))
    return r

def load_data():
    data = []
    with open(FILE, 'r', encoding='utf-8') as f:
        for line in f:
            data.extend(process_line(line))
    return sorted(set(data))

d = load_data()

for i in range(d[-1][0]):
    matches = [t for t in d if t[0] == i]

# NOTE: I couldn't figure out the math behind the translation process from "list of node relationships" to "map"