def normalize_name(s: str) -> str:
    return " ".join(w.capitalize() for w in s.strip().split())
quota = {'A': 100, 'B': 500, 'C': 200}
t = int(input().strip())
rows = []
for i in range(1, t + 1):
    raw_name = input().rstrip()
    typ, a, b = input().split()
    a, b = int(a), int(b)
    used = b - a
    q = quota[typ.upper()]

    in_quota  = min(used, q) * 450
    over_kwh  = max(0, used - q)
    over_cost = over_kwh * 1000
    vat       = over_cost // 20
    total     = in_quota + over_cost + vat

    rows.append((total, f"KH{i:02d}", normalize_name(raw_name),
                 in_quota, over_cost, vat, total))

rows.sort(key=lambda x: -x[0])

for _, code, name, inq, overc, vat, total in rows:
    print(code, name, inq, overc, vat, total)
