def check(s):
    sum = 0
    if s[0] != '8' or s[-1] != '8':
        return False
    for i in range(len(s)):
        if s[i] != s[len(s) - 1 - i]:
            return False
        sum += int(s[i])
    if sum % 10 != 0:
        return False
    return True
n = int(input())
for _ in range(n):
    s = input()
    if check(s):
        print("YES")
    else:
        print("NO")
        