from itertools import *
k = 0
for i in set(permutations("ХОЧУ СОТКУ")):
    s = "".join(i)
    if s[0] != "У" and " У" not in s:
        if s[0] != " " and s[-1] != " ":
            k+=1
print(k-1)











