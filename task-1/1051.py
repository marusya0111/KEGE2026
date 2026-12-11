from itertools import *
graph = "AB BH HF FD DC EC AE AH GF EG GC".split()
matrix = "567 348 278 27 168 15 134 235".split()
print(*range(1,10))

for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix [line.index(j)] for i,j in graph):
        print(*line)
















