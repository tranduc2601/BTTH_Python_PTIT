import sys
def digit_sum(x: int) -> int:
    return sum(int(c) for c in str(x))
t = int(sys.stdin.readline().strip())

for _ in range(t):
    n = int(sys.stdin.readline().strip())
    arr = []
    while len(arr) < n:
        line = sys.stdin.readline()
        if not line:
            break
        arr.extend(map(int, line.split()))

    arr.sort(key=lambda x: (digit_sum(x), x))
    print(*arr)
