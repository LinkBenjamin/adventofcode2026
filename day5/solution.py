import itertools

def parse_button(b: str, value: int) -> tuple[int, bool]:
    t = b.strip()[1:-1]

    if '->' in t:
        vals = t.split("->")
        return int(str(value).replace(vals[0],vals[1])), False

    if t == 'bksp':
        return int(value/10),False

    if t == 'oct':
        a = int(format(value,'o'))
        if len(str(a)) > 4:
            return value,True
        return a,False

    if t[0] == '*':
        a = value * int(t[1])
        if len(str(a)) > 4:
            return value,True
        return a,False

    if t[0] == '/':
        return int(value / int(t[1])),False

    if len(str(value * 10)) > 4:
        return value,True

    return (value * 10) + int(t),False

def get_number(t) -> int:
    value = 0
    for b in t:
        v = parse_button(b, value)
        value = v[0]
        if v[1]:
            return value
    return value


FILE="sample.txt"
buttons=[]
with open(FILE, 'r', encoding='utf-8') as f:
    buttons = f.read().split(" ")

perms = []
for i in range(10):
    perms.append(itertools.product(buttons,repeat=i))

flat_list = [p for perm_obj in perms for p in perm_obj]

s = []
for p in flat_list:
    g = get_number(p)
    s.append(g)

print(sum(set(s)))