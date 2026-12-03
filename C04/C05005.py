t = int(input())
for k in range(t):
    n , m = map(int, input().split())
    a = [list(map(int, input().split())) for i in range(n)]
    print(f"Test {k+1}:")
    for i in range(n):
        for j in range(m):
            if i != 0 and j != 0 :
                print(a[i][j],end = " ")
        print()