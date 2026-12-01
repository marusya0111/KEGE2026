# from itertools import product
# k = 0
# for i in range(5,8):
#     for i in product(sorted("БЕРСК"),repeat = i):
#         k+=1
# print(k)

# from itertools import product
# k = 0
# for i in product(sorted("МОЛЬ"),repeat = 5):
#     s = "".join(i)
#     if "ОЬ" not in s and "ЬЬ" not in s and s[0] != "Ь" and s.count("М") >= 0 and s.count("О") >= 0 and s.count("Л") >= 0 and s.count("Ь") >= 0:
#         k+=1
# print(k)

#5зад
# from string import printable as alph
# def conv(num, sys):
#     res = ''
#     while num != 0:
#         res += alph[num % sys]
#         num //= sys
#     return res[::-1] if res else '0'
# a = []
# for N in range(1,1000):
#     R = conv(N,9)
#     if R[0] == "7":
#         R = R.replace("6","*")
#         R = R.replace("3", "6")
#         R = R.replace("*", "3")
#         R = "34"+ R
#     else:
#         R = R + "45"
#         R = "3" + R[1:]
#     R = int(R,9)
#     if R < 2876:
#         a.append([R,N])
# print(max(a))
#[2795, 79]

from string import printable as alph
# for x in alph[1:35]:
#     num_1 = int(f"6{x}QR{x}",35)
#     num_2 = int(f"{x}59SH",35)
#     num_3 = int(f"PH{x}69YW",35)
#     num = num_1 + num_2 + num_3
#     a = int(max(str(num),key = lambda x: [str(num).count(x),x]))
#     if num % a**2 == 0:
#         print(num//a**2)

# for p in range(int(max("R4T3NK4"),36)+1,37):
#     for s in range(int(max("B0"),36)+1-2,35):
#         num_1 = int("R4",p-1)
#         num_2 = int("B0", s+2)
#         num_3 = int("T3NK4",p)
#         if  num_1 + num_2 + num_3 == 23593399:
#             print(p*s)







