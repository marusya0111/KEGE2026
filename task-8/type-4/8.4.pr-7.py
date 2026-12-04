from itertools import *
k = 0
for i in set(permutations("АМФИБРАХИЙ")):
    s = "".join(i)
    if "Б" in s[4] and "Р" in s[5]:
        k +=1
print(k)


















