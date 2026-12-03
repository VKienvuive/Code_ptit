n = int(input())
for _ in range(n):
    s = input()
    word = s.split()
    for i in range(1 , len(word)):
        word[i] = word[i].lower()
        res = word[i][0].upper() + word[i][1:]
        if i == len(word) - 1:
            print(res + ',',end="")
        else:
            print(res, end=" ")
    print(' ' + word[0].upper())

        