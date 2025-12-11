s = input().strip()
n = len(s)

# 1. Check all 1-digit subsequences
for ch in s:
    if int(ch) % 8 == 0:
        print("YES")
        print(ch)
        exit()

# 2. Check all 2-digit subsequences
for i in range(n):
    if s[i] == '0':  # multi-digit numbers cannot start with 0
        continue
    for j in range(i + 1, n):
        num = int(s[i] + s[j])
        if num % 8 == 0:
            print("YES")
            print(s[i] + s[j])
            exit()

# 3. Check all 3-digit subsequences
for i in range(n):
    if s[i] == '0':
        continue
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            num = int(s[i] + s[j] + s[k])
            if num % 8 == 0:
                print("YES")
                print(s[i] + s[j] + s[k])
                exit()

print("NO")
