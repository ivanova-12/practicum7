n = input()
st = ''
for i in range(len(n)):
    if (i + 1) % 3 == 0:
        st += n[i]
print(st)


