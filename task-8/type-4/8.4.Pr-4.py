from itertools import *
k = 0
for i in set(permutations("ПРОБНИК")):
    s = ''.join(i)
    for i in "ПРБНК":
        s = s.replace(i,"*")
    for i in "ОИ":
        s = s.replace(i,"!")
    if "*" in s[0] and "*" in s[-1] and "!!" not in s:
        k +=1
print(k)













