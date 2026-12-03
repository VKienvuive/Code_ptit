def check(s):
    even = 0
    odd = 0
    if s[0] == '0': return "INVALID"
    for i in range(len(s)):
        if s[i].isdigit():
            if int(s[i]) % 2 == 0:
                even += 1
            else:
                odd += 1
        else :return "INVALID"
    if len(s) % 2 != 0 and odd > even:
        return "YES"
    elif len(s) % 2 == 0 and even > odd:
        return "YES"
    return "NO"
n = int(input())    
for _ in range(n):
    s = input()
    print(check(s))
