flag = False
while flag == False:
    n = int(input('Введите, пожалуйста, число:'))
    if n ** 0.5 == int(n ** 0.5):
        print('да, это полный квадрат')
        flag = True
    else:
        print('к сожалению, это не полный квадрат')
        flag = False



