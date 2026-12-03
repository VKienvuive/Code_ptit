t = int(input())
for k in range(t):
    m , n = map(int,input().split())
    matrix = [list(map(int,input().split())) for i in range (m)]
    row = [0] * (10)
    column = [0] * (10)
    print(f"Test {k + 1}:")
    for i in range(m):
        for j in range(n):
            row[i] += matrix[i][j]
    max1 = max(row)
    vtr, vtc = -1 , -1
    for i in range(10):
        if max1 == row[i] : 
            vtr = i 
    for i in range(m):
        if i != vtr :
            for j in range(n):
                column[j] = matrix[i][j]
    max2 = max(column)
    for i in range(10):
        if max2 == column[i]: vtc = i
    for i in range(m):
        if i != vtr:
            for j in range(n):
                if j != vtc :
                    print(matrix[i][j],end=" ")
            print()   