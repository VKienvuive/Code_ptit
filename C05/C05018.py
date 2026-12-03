t1 = int(input())
for x in range(t1):
    n = int(input())
    matrix = [[0] * n for i in range(n)]
    print(f"Test {x + 1}:")
    num = n**2
    l , r = 0 , n - 1
    t , b = 0 , n - 1
    while num > 0 :
        for i in range(l , r + 1):
            matrix[t][i] += num 
            num -= 1
        t += 1
        for i in range(t , b + 1):
            matrix[i][r] += num
            num -= 1
        r -= 1
        for i in range(r , l - 1 , - 1):
            matrix[b][i] += num
            num -= 1
        b -= 1
        for i in range(b , t - 1 , -1 ):
            matrix[i][l] += num
            num -= 1
        l += 1
    for row in matrix :
        print(*row)