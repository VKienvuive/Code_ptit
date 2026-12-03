m , n = map(int,input().split())
matrix = [list(map(int,input().split())) for i in range (m)]
a , b = map(int,input().split())
for j in range(m):
    matrix[j][a - 1] , matrix[j][b- 1] = matrix[j][b - 1] , matrix[j][a - 1]
for row in matrix :
    print(*row)