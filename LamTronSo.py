t = int(input())
for _ in range(t):
    n = int(input())
    p = 10
    while n > p:
        r = n % p
        if r >= p // 2:
            n += p - r
        else:
            n -= r
        p *= 10
    print(n)
