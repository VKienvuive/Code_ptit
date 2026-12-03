n = int(input())
for _ in range(n):
    s1 = input().split()
    s2 = input().split()
    res =[]
    for x in s1:
        if x not in s2 and x not in res:
            res.append(x)
        res.sort()
    print(*res, end=" ")
    print()