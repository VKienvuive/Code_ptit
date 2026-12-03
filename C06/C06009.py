def digit(x):
    return x.split()[-1].replace('.', '')
def check_1(x):
    s = digit(x)
    for i in range(len(s) - 1):
        if s[i] >= s[i + 1]:
            return False
    return True
def check_2(x):
    s = digit(x)
    for i in range(len(s)):
        if s[i] != s[0]:
            return False
    return True
def check_3(x):
    s = digit(x)
    for i in range(len(s) - 1):
        if s[i] != '6' and s[i] != '8':
            return False
    return True
def check_4(x):
    s = digit(x)
    return s[0] == s[1] == s[2] and s[3] == s[4]
def check(x):
    if check_1(x) or check_2(x) or check_3(x) or check_4(x):
        return True
    return False    
n = int(input().strip())
for _ in range(n):
    x = input().strip()
    if check(x):
        print("YES")
    else:
        print("NO")