a = []
for N in range(1,10_000):
    R = bin(N)[2:]
    #R = f"{N:b}"
    if N % 3 == 0:
        R = R + R[-3:]
    else:
        os = (N%3)*3
        o_2 = bin(os)[2:]
    R = int(R,2)
    a.append([abs(130-R),N])
#                   мнимальный первый элемент, второй элемент максимальный
print(min(a,key = lambda x:(x[0],-x[1])))