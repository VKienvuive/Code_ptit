s = input()
res = []
word = s.split()
for x in word:
    if x not in res:
        res.append(x)
print(*res , end= " ")