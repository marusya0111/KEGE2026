from itertools import *
from string import printable as alph
k = 0
for i in set(permutations(alph[:10],r = 6)):
    s = "".join(i)
    if s[0] != "0" and int(s) % 4 == 0:
        for i in alph[:10:2]:
            s = s.replace(i,"*")
        if "**" not in s:
            k+=1
print(k)



