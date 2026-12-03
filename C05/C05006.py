n , m  = map(int,input().split())
matrix = [list(map(int,input().split())) for i in range(n)]
a , b = map(int,input().split())
for i in range (m):
    matrix[a - 1][i] , matrix[b - 1][i] = matrix[b - 1][i] , matrix[a- 1][i]
for row in matrix:
    print(*row,end= " ")
    print()
