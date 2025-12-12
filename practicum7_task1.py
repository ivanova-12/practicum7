cnt = 0
sp = []
for i in range(100, 1000):
    if i % 17 == 0:
        cnt += 1
        sp.append(str(i))

print(' '.join(sp))
print(cnt)

