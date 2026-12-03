t = int(input())
for x in range(t):
    t -= 1
    n , m = map(int,input().split())
    matrix = [list(map(int,input().split())) for i in range(n)]
    print(f"Test {x + 1}:")
    for i in range(n):
        for j in range(m):
            for i1 in range(i , n):
                for j1 in range(j , m):
                    if matrix[i][j] > matrix[i1][j1]:
                        matrix[i][j] , matrix[i1][j1] = matrix[i1][j1] , matrix[i][j]
    for row in matrix:
        print(*row)