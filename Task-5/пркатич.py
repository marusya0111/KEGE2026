# a = []
# for N in range (1,10_000):
#     R = bin(N)[2:]
#     #sumi = sum(map(int,R))
#     sumi = R.count("1")
#     if sumi % 2 == 0:
#         R = "11" + R[2:] + "1"
#     else:
#         if R.count("1") > R.count("0"):
#             R = R + "0"
#         else:
#             R =R + "1"
#     R = int(R,2)
#     if R >271:
#         a.append(N)
# print(min(a))
# from string import printable as alph
# def conv (num,sys):
#     res = ""
#     while num:
#         res = res + alph[num%sys]
#         num = num//sys
#     return res[::-1] if res else "0"
# #
# #
# #
# a = []
# for N in range(1,1000):
#     R = conv(N,3)
#     if N % 3 == 0:
#         R = R + R[-2:]
#     else:
#         sum_2 = (sum(map(int, R)))*3
#         s = conv(sum_2,3)
#         R = R + str(s)
#     R = int(R,3)
#     if R >208 and R %2 !=0:
#         a.append(R)
# print(min(a))



# R = "12345"
# print(R[-2:])


# print(bin(2027))
# 11111101011





