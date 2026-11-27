from itertools import product
cnt = 0
for i in product("ВИШНЯ",repeat = 6):
    s = "".join(i)
    if s.count("В") <= 1 and s[0] != "Ш" and s[-1] not in "ИЯ":
        cnt+=1
        print(cnt)

