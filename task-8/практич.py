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

# from itertools import product
# from string import printable as alph
# k = 0
# c = 0
# for i in product(sorted("ЦВЕТОК"),repeat = 6):
#     s = "".join(i)
#     k +=1
#     if k % 2 != 0 and s.count("В") == 0 and s.count("Е") == 0 or s.count("К") == 0 and s.count("Т") == 2 and s.count("Ц") == 1:
#         c+=1
# print(c)
#
# k =0
# for i in product(alph[:7],repeat = 7):
#     s = "".join(i)
#     if s[0] != "0":
#         for i in"0246":
#             s = s.replace(i,"*")
#         if s.count("*") == 2:
#             k +=1
# print(k)

#5
# a = []
# for N in [5]:
#     R = bin(N)[2:]
#     if N % 2 ==0:
#         R = "10" + R
#     else:
#         R = "1" + R + "01"
#     R = int(R,2)
# print(R)
#     if R >= 190:
#         a.append(N)
# print(min(a))

# k =0
# for i in product("ДГИАШЭ", repeat = 5):
#     s = "".join(i)
#     if (s[0] not in "ИАЭ") or (s[-1] not in "ДГШ"):
#         k+=1
# print(k)


from itertools import product
k = 0
from string import printable as alph
for i in product(alph[:9],repeat = 5):
    s = "".join(i)
    if s[0] != 0 and s.count("5") ==1 and "11" not in s and "22" not in s and "33" not in s and "44" not in s and "55" not in s and "66" not in s and "77" not in s and "88" not in s:
        k +=1
print(k)


# from itertools import product
# k = 0
# for i in product(sorted("ПЛАНЕР"),repeat = 6):
#      s = "".join(i)
#      k +=1
#      if k% 2 != 0 and s.count("П") == 0 and s.count("Р") == 0 and s.count("А") == 2 and s.count("Н") == 1:
#          print(k)


