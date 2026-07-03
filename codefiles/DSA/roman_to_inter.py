# given hash map
map = {}
map['I'] = 1
map['V'] = 5
map['X'] = 10
map['L'] = 50
map['C'] = 100
map['M'] = 1000


# s = 'LC'  # 51
# intger_map = []
# for i in s:
#     for k, v in map.items():
#         if k == i:
#             intger_map.append(v)
# print(intger_map)


# n = len(intger_map)
# while n > 0:
#     r = n % 10

res = 0
s = 'MCMXCIV'
n = len(s)
for i in range(0, len(s)-1):
    if map.get(s[i], 0) > map.get(s[i+1], 0):
        res += map.get(s[i])
        print('line 29', res, end=' ')
        print()

    else:
        res += -1*map.get(s[i])
        print('line 33', res, end=' ')
        print()


res += map.get(s[-1])
print(res)
print(1994 == res)
