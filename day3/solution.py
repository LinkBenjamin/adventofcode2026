FILE = "testdata.txt"

def load_data():
    data_set = []
    row = 0
    col = 0
    with open(FILE, 'r', encoding='utf-8') as f:
        for line in f:
            row +=1
            col = 0
            for char in line:
                col +=1
                if char == '#':
                    data_set.append((row,col))
    return data_set

data = load_data()

squares = []
# for each of the trees
for item in data:
    row_matches = [t for t in data if t[0] == item[0]] 
    for h_neighbor in row_matches:
        # calculate the distance to make a square
        d = h_neighbor[1] - item[1]
        # eliminate the case where i'm a distance 0 square
        if d > 0 and (item[0]+d, item[1]) in data and (item[0]+d, item[1]+d) in data:
            squares.append((item, h_neighbor, (item[0]+d, item[1]), (item[0]+d, item[1]+d)))

unique_unordered = list(set(tuple(sorted(square)) for square in squares))
print(len(unique_unordered))
