points = [[0,0],[2,2],[3,10],[5,2],[7,0]]

for i, v in enumerate(points):
    print(i, v)


for i, (v, w) in enumerate(points):
    print(f"{i} --> {v}, {w}")