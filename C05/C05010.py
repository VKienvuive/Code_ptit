def is_prime(n):
    if n == 0 or n == 1 : return False
    if n == 2 : return True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0 : return False
    return True
n = int(input())
matrix = [list(map(int,input().split())) for i in range(n)]
sum = 0
for i in range(n):
    for j in range(i, n):
        if is_prime(matrix[i][j]) :
            sum += matrix[i][j]
print(sum)