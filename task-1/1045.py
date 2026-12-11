from itertools import *
graph = "AC CB HB HD DA HF FE GE GC GA".split()
matrix = "368 34 126 27 67 135 458 17".split()
print(*range(1,10))

for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix [line.index(j)] for i,j in graph):
        print(*line)