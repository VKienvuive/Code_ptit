f = [0] * (51)
n = int(input())
matrix = [list(map(int,input().split())) for i in range(n)]
for i in range (n):    
        for j in range (n):
            if i == j and n - i - 1 != j :
                matrix[i][j] , matrix[i][n - j - 1] = matrix[i][n - j - 1] , matrix[i][j]
for row in matrix:
    print(*row)
