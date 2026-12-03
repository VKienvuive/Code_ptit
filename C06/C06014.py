n = int(input())
for _ in range(n):
    s = input()
    word = s.split()
    for x in word:
        x = x.lower()
        res = x[0].upper() + x[1:]
        print(res, end=" ")
    print()