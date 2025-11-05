n = input().strip()

count_4 = n.count('4')
count_7 = n.count('7')

total = count_4 + count_7

if total == 4 or total == 7:
    print("YES")
else:
    print("NO")
