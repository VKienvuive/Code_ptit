M = 1000
f = [1] * (M + 1)
def snt():
    f[0] = f[1] = 0
    for i in range(2, int(M**0.5) + 1):
        if f[i] :
            for j in range(i*i, M + 1 , i):
                f[j] = 0
snt()
n = int(input())
matrix = [list(map(int,input().split())) for i in range(n)]
cs , max1 = -1 , -1
vt = -1 
for row in matrix:
    vt += 1
    d = 0
    for x in row :
        if f[x]:
            d += 1
    if d > max1 :
        cs = vt
        max1 = d
print(cs + 1)
for i in range(n):
    if f[matrix[cs][i]] :
        print(matrix[cs][i],end=" ")
