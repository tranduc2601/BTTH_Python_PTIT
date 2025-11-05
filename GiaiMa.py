t = int(input())
for _ in range(t):
    s = input().strip()
    result = ""
    char = ""
    for ch in s:
        if ch.isalpha():
            char = ch
        else:
            result += char * int(ch)
    print(result)
