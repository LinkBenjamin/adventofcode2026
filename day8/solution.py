FILE="testdata.txt"

def load_data():
    with open(FILE,'r',encoding='utf-8') as f:
        se = f.readline().split(":")[1].strip()
        st = int(f.readline().split(": ")[1].strip())
        pl = int(f.readline().split(": ")[1].strip())
    return (se, st, pl)

def iterate(s:str,c:int):
    newstr = s[c-1:c+c-1]
    return s + newstr[::-1]

seed, pw_start, pw_len = load_data()
min_chars = pw_start + pw_len

count = 1
while len(seed) < min_chars:
    seed = iterate(seed,count)
    count += 1

print(f"Password = {seed[pw_start-1:pw_start+pw_len-1]}")
