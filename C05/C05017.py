t1 = int(input())
while t1> 0 :
    t1 -= 1
    n , m = map(int,input().split())
    a = list(map(int,input().split()))
    matrix = [[0] * m for i in range(n)]
    k = 0
    for i in range(n):
        for j in range(m):
            matrix[i][j] += a[k]
            k += 1
    l , r = 0 , m - 1
    t , b = 0 , n - 1
    tich = n * m
    while l <= r and t <= b and tich > 0:
        for i in range(l , r + 1):
            tich -= 1
            print(matrix[t][i] ,end = " ")
        if tich == 0 : break
        t += 1
        for i in range(t , b + 1):
            tich -= 1
            print(matrix[i][r] , end=" ")
        if tich == 0 : break
        r -= 1
        for i in range(r , l - 1 , -1):
            tich -= 1
            print(matrix[b][i] , end=" ")
        if tich == 0: break
        b -= 1
        for i in range(b , t - 1 , - 1):
            tich -= 1
            print(matrix[i][l], end = " ")
        if tich == 0 : break
        l += 1
    print()