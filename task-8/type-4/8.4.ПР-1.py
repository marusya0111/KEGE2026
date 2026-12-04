# from itertools import permutations
# ans = 0
# k = 0
# for i in set(permutations("ВОРОНА")):
#     s = "".join(i)
#     if "ОО" not in s and "ОА" not in s and "АО" not in s:
#         k+=1
# print(k)

from itertools import permutations
ans = 0
k = 0
for i in set(permutations("ВОРОНА")):
    s = "".join(i)
    for i in "ОА":
        s = s.replace(i,"*")
    if "**" not in s:
        k+=1
print(k)
#72




