import math

t = int(input())  # số lượng test
for _ in range(t):
    n = int(input().strip())
    m = int(str(n)[::-1])  # đảo ngược số
    if math.gcd(n, m) == 1:
        print("YES")
    else:
        print("NO")
