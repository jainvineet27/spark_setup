s = 'tree'
d = {}
for i in s:
    if i not in d:
        d[i] = 1
    else:
        d[i] = d.get(i, 0)+1
print(d)
# N
d2 = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
# NLOGN
for k, v in d2.items():
    print(k*v, end='')
print()
# N
''' Another approach'''
d3 = dict(sorted(d.items(), key=lambda x: (-x[1], x[0])))
'''  asciii sorting... '''
