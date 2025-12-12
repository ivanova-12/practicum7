n = int(input())
k = 1
sp = [1]
for i in range(1, n):
    k = k * 2
    if k <= n:
        sp.append(k)
    else:
        break

for j in sp:
    print(j)