f = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] 

def check(s):
    f1 = [0] * (10)
    if s[0] == '0': return "INVALID"
    for char in s:
        if char not in f:
            return "INVALID"
        f1[int(char)] = 1
    if 0 in f1 :
        return False
    return True
n = int(input())
for _ in range(n):
    s = input()
    if check(s) == "INVALID":
        print("INVALID")
    elif check(s):
        print("YES")
    else:
        print("NO")