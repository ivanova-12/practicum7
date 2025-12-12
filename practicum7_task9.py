n, k, r = map(int, input().split())
cnt = 1
while n < r:
    n = n + n * (k/100)
    cnt += 1

print(cnt)
