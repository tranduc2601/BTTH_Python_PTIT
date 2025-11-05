import sys

# Đọc N
n = int(sys.stdin.readline().strip())
scores = []
while len(scores) < n:
    line = sys.stdin.readline()
    if not line:
        break
    tokens = line.replace(',', ' ').split()
    for tk in tokens:
        try:
            scores.append(float(tk))
        except ValueError:
            pass

mn = min(scores)
mx = max(scores)
filtered = [x for x in scores if x != mn and x != mx]

avg = sum(filtered) / len(filtered)
print(f"{avg:.2f}")
