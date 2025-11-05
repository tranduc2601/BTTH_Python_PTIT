import os
def is_int32(s: str) -> bool:
    if not s:
        return False
    t = s
    if t[0] in '+-':
        if len(t) == 1:
            return False
        t = t[1:]
    if not t.isdigit():
        return False
    try:
        v = int(s)
    except:
        return False
    return -2**31 <= v <= 2**31 - 1
tokens = []
if os.path.exists('DATA.in'):
    with open('DATA.in', 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            tokens.extend(line.split())
else:
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "":
            break
        lines.append(line)
    for line in lines:
        tokens.extend(line.split())
kept = [w for w in tokens if not is_int32(w)]
kept.sort()
print(" ".join(kept))
