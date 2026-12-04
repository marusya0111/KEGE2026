# from itertools import *
#Буквы в алфавитном порядке
# alph = sorted("АВЛОР")
#Буквы в обратном алфавитном порядке
# alph = sorted("АВЛОР",reverse = True)

# # Формирует все возможные комбинации с повторениями
# for val in product("фокус",repeat = 5):
#     val = "".join(val)
#
# for posi, val in enumerate(product("фокус", repeat = 5)):
#     val ="".join(val)

# eval(' and '.join(map(str, [val.count(i) == 1 for i in 'ПОБЕДА']))) or \
#         sum(val.count(i) == 1 for i in 'ПОБЕДА') == 6 or \
#         all(val.count(i) == 1 for i in 'ПОБЕДА') or \
#         len(set(val)) == len(val)

#my
# from itertools import product
# num = 0
# for i in product(sorted("ЯНВАРЬ"),repeat = 5):
#     s = "".join(i)
#     num+=1
#     if s[0] != "Я" and s.count("Ь")<=1 and "ЯЯ" not in s:
#         print(num)

#формирует все возможные перестановки
from itertools import *
for i in set(permutations("123")):
    val = "".join(i)












