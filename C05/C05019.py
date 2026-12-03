M = 1000000
f = [1] * (M + 1)
def snt():
    f[0] = f[1] = 0
    for i in range(2 , int(M**0.5) + 1):
        if f[i] :
            for j in range(i*i , M + 1, i ):
                f[j] = 0
snt()
is_prime = []
def prime():
    d = 0
    x = 2 
    while d <= 361:
        if f[x] :
            is_prime.append(x)
            d += 1
        x += 1
prime()
t1 = int(input())
for x in range(t1):
    n = int(input())
    print(f"Test {x+1}:")
    matrix = [[0] * n for i in range(n)]
    num = 0
    l , r = 0 , n - 1
    t , b = 0 , n - 1
    while num < n * n :
        for i in range(l , r + 1):
            matrix[t][i] += is_prime[num] 
            num += 1
        t += 1
        for i in range(t , b + 1):
            matrix[i][r] += is_prime[num]
            num += 1
        r -= 1
        for i in range(r , l - 1 , - 1):
            matrix[b][i] += is_prime[num]
            num += 1
        b -= 1
        for i in range(b , t - 1 , -1 ):
            matrix[i][l] += is_prime[num]
            num += 1
        l += 1
    for row in matrix:
        print(*row)