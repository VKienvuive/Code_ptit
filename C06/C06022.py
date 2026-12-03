n = int(input())
for i in range(n):
    s1 = input().split()
    s2 = input()
    print(f"Test {i+1}:",end=" ")
    s2 = s2.lower()
    for x in s1:
        if x.lower() != s2:
            print(x, end=" ")
    print()
    