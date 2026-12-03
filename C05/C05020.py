fibo = [0 , 1]
def fb():
    f0 = 0
    f1 = 1 
    for i in range(90):
        fn = f0 + f1
        fibo.append(fn)
        f0 = f1
        f1 = fn
fb()
n = int(input())
matrix = [[0] * n for i in range(n)]
num = 0
l , r = 0 , n - 1
t , b = 0 , n - 1
while num < n * n :
    for i in range(l , r + 1):
        matrix[t][i] += fibo[num] 
        num += 1
    t += 1
    for i in range(t , b + 1):
        matrix[i][r] += fibo[num]
        num += 1
    r -= 1
    for i in range(r , l - 1 , - 1):
        matrix[b][i] += fibo[num]
        num += 1
    b -= 1
    for i in range(b , t - 1 , -1 ):
        matrix[i][l] += fibo[num]
        num += 1
    l += 1
for row in matrix:
    print(*row)