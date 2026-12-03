import sys

a = []
b = []

s = sys.stdin.read().lower().split()

for x in s:
    if x not in a:
        a.append(x)
        b.append(1)
    else:
        vt = a.index(x)
        b[vt] += 1

for i in range(len(a)):
    print(a[i], b[i])