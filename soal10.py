n, m = map(int, input().split())
for i in range(n):
    s = ""
    for j in range(m):
        if (i + j) % 2 == 0:
            s += "*"
        else:
            s += "#"
    print(s)
