f = [0] * (10)
f[2] = f[3] = f[5] = f[7] = 1
def check(s):
    for i in range(len(s)):
        if f[int(s[i])] == 0:
            return False
        if s[i] != s[len(s) - 1 - i]:
            return False   
    return True
n = int(input())
for _ in range(n):
    s = input()
    if check(s):
        print("YES")
    else:
        print("NO")