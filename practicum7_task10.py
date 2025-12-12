n = float(input())
sp = []
while n != 0:
    n = float(input())
    if n > 0:
        sp.append(n)

cnt = 0
for i in range(len(sp) - 1):
    if sp[i + 1] - sp[i] < 0:
        cnt += 1

print(cnt)