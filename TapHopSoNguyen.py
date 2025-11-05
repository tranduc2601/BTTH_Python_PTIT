def read_list(k: int):
    arr = []
    while len(arr) < k:
        line = input()
        if not line:
            continue
        arr.extend(map(int, line.split()))
    return arr[:k]
n, m = map(int, input().split())
a = read_list(n)
b = read_list(m)
A, B = set(a), set(b)
def out(s):
    print(*sorted(s)) if s else print()
out(A & B)
out(A - B)
out(B - A)
