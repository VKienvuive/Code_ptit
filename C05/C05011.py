def main():
    data = open(0).read().split()
    idx = 0

    t = int(data[idx]); idx += 1

    for tc in range(1, t + 1):
        n = int(data[idx]); m = int(data[idx + 1])
        idx += 2

        a = []
        for _ in range(n):
            a.append(list(map(int, data[idx:idx + m])))
            idx += m

        print(f"Test {tc}:")
        for i in range(n):
            row = []
            for j in range(n):
                s = 0
                for x in range(m):
                    s += a[i][x] * a[j][x]
                row.append(s)
            print(*row)

main()