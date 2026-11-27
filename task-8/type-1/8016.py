from itertools import product
num = 0
cnt = 0
for i in product(sorted("АВЛОР"),repeat = 4):
    cnt+=1
    s ="".join(i)
    if s[0] == "Л":
        print(cnt)
        break

