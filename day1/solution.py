from collections import Counter

FILE = "testdata.txt"

def load_data():
    lines = []
    with open(FILE, 'r', encoding='utf-8') as f:
        for line in f:
            lines.append(int(line.strip()))
    return lines

data = load_data()
top = Counter(data).most_common(3)
bottom = Counter(data).most_common()[:-4:-1]

print(top[0][0] * top[1][0] * top[2][0])
print(bottom[0][0] * bottom[1][0] * bottom[2][0])