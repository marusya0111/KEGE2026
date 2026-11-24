from itertools import product
a = []
alph = sorted("фокус")
for posi,val in enumerate(product(alph,repeat = 5),start = 1):
    val = "".join(val)
    if "Ф" not in val and val.count("у") == 2:
        a.append(posi)
print(max(a))








