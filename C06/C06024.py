n = int(input())
for _ in range(n):
    a = input()
    b = input()
    if len(a) > len(b):
        for i in range(len(b),len(a)):
            b = '0' + b
    elif len(b) > len(a):
        for i in range(len(a),len(b)):
            a = '0' + a
    c = [0] * (len(a) + 1)
    for i in range(len(a) - 1, -1, -1):
        c[i + 1] = int(a[i]) + int(b[i]) + c[i + 1]
        if c[i + 1] >= 10:
            c[i + 1] -= 10
            c[i] += 1
    if c[0] != 0:
        print(c[0],end="")
    print(*c[1:],sep="")