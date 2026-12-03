def check(s):
    for i in range(len(s)):
        if int(s[i]) % 2 != 0 : return False
        if s[i] != s[len(s) - 1 - i] : return False
    return True
n = int(input())
for _ in range(n):
    s = input()
    if check(s):
        print("YES")
    else:
        print("NO")
        