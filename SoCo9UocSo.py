import math

N = int(input().strip())

M = math.isqrt(N)
isprime = [True] * (M + 1)
if M >= 0:
    isprime[0] = False
if M >= 1:
    isprime[1] = False
for i in range(2, int(M ** 0.5) + 1):
    if isprime[i]:
        step = i
        start = i * i
        isprime[start:M + 1:step] = [False] * (((M - start) // step) + 1)
primes = [i for i in range(2, M + 1) if isprime[i]]

def int_root8(n: int) -> int:
    if n < 1:
        return 0
    lo, hi = 1, max(1, int(n ** 0.125) + 3)
    ans = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        pow8 = mid ** 8
        if pow8 <= n:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans

r8 = int_root8(N)
count_p8 = 0
for p in primes:
    if p <= r8:
        count_p8 += 1
    else:
        break

cnt_pairs = 0
j = len(primes) - 1
for i in range(len(primes)):
    p = primes[i]
    while j > i and p * primes[j] > M:
        j -= 1
    if j <= i:
        break
    cnt_pairs += (j - i)

print(count_p8 + cnt_pairs)
