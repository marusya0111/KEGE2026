from itertools import *
from string import printable as alph
k = 0
for i in set(permutations(("РОСОМАХА"),r = 8)):
    s = "".join(i)
    for i in "ОА":
        s = s.replace(i,"*")
    for i in "РСМХ":
        s = s.replace(i,"+")
    if "**" not in s and "++" not in s:
        k+=1
print(k)






