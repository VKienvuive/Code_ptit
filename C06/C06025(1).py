n = int(input())
for _ in range(n):
    a = input()
    b = input()
    if a == b :
        print(0)
    else :
        if len(a) > len(b):
            for i in range(len(b),len(a)):
                b = '0' + b
        elif len(b) > len(a):
            for i in range(len(a),len(b)):
                a = '0' + a
        c = [0] * (len(a) + 1)
        if a < b : a , b = b , a
        for i in range(len(a) - 1, -1, -1):
            c[i + 1] = int(a[i]) - int(b[i]) + c[i + 1]
            if c[i + 1] < 0:
                c[i + 1] += 10
                c[i] -= 1
        for i in range(len(c)):
            if c[i] != 0:
                c = c[i:]
                break
        print(*c,sep="")
