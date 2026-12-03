import sys 
words = sys.stdin.read().split()
count = {}
max_len = 0
for x in words:
    x1 = x.lower()
    if x1 == x1[::-1]:
        if len(x)  > max_len:
            max_len = len(x)
        if x in count:
            count[x] += 1
        else:
            count[x] = 1
for w, c in count.items():
    if len(w) == max_len:
        print(w, c, end=" ")
        print()
