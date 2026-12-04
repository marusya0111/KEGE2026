from itertools import *
k = 0
for i in set(permutations("ЗАПИСЬ")):
    s = "".join(i)
    if s[0] != "Ь":
        for i in "АИ":
            s = s.replace(i,"*")
        if "*Ь" not in s:
            k += 1
print(k)







