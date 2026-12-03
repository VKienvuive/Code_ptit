s = input()
l = [0] * (51)
l[0] = 1
for i in range(len(s)):
    max_len = 0
    for j in range(i):
        if s[j] < s[i]:
            max_len = max(max_len, l[j])
    l[i] = max_len + 1

print(26 - max(l))