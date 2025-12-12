Flag = True
n = int(input())
if n == 1 or n == 2:
    print('верно')
elif n % 2 == 0:
    while n > 1:
        if n % 2 == 0:
            n = n / 2
        else:
            Flag = False
            print('неверно')
            break
else:
    Flag = False
    print('неверно')

if Flag:
    print('верно')

