FILE = "testdata.txt"

first = []
later = []
def store_coords(a):
    b = a.replace("=",",").split(",")
    return (b[0],int(b[1]),int(b[2]))

def load_data():
    with open(FILE, 'r', encoding='utf-8') as f:
        for line in f.readlines():
            a = line.replace(" is at ", "=").replace(" from ", "|").replace(" is between ", "#").replace(" and ",",").replace(" is ","|").strip()
            print(a)
            if '=' in a:
                first.append(store_coords(a))
            else:
                later.append(a)

def process_entry(e):
    if '#' in e:
        name, values = e.split("#")
        vals = values.split(",")
        m1 = next((t for t in first if t[0] == vals[0]), None)
        m2 = next((t for t in first if t[0] == vals[1]), None)

        if m1 and m2:
            x = (name, int((m1[1]+m2[1])/2), int((m1[2]+m2[2])/2))
            return x

        return None

    name, offsets, source = e.split("|")
    offs = offsets.split(",")
    o1 = int(offs[0])
    o2 = int(offs[1])
    m3 = next((t for t in first if t[0] == source), None)

    if m3:
        y = (name, m3[1]+o1, m3[2]+o2)
        return y
    return None

load_data()

while len(later) > 0:
    print(f"{len(later)} to go")
    laterer = []
    new_found = False
    for entry in later:
        solution = process_entry(entry)
        if solution:
            new_found = True
            if solution[0] == "SHOVEL":
                print(f"SHOVEL FOUND: {solution[1]},{solution[2]}")
            first.append(solution)
        else:
            laterer.append(entry)
    if not new_found:
        exit()
    later = laterer