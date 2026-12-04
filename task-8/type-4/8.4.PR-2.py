from itertools import *
k = 0
for i in set(permutations("ЛЕВИОСА")):
    s = "".join(i)
    if s[0] not in "ЕОАИ" and s[3] not in "ЛВС":
        k +=1
print(k)
