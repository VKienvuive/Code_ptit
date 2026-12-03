def main():
    tokens = []
    while True:
        try:
            tokens += input().split()
        except EOFError:
            break

    n, m, k = int(tokens[0]), int(tokens[1]), int(tokens[2])
    pos = list(map(int, tokens[3:3 + m]))

    covered = [False] * (n + 1)
    for x in pos:
        for j in range(max(1, x - k), min(n, x + k) + 1):
            covered[j] = True

    ans = 0
    for i in range(1, n + 1):
        if not covered[i]:
            ans += 1
            p = min(n, i + k)  # vị trí đặt đèn mới
            for j in range(max(1, p - k), min(n, p + k) + 1):
                covered[j] = True

    print(ans)

main()