# Составить функцию, которая выполнит суммирование числового ряда.
def chislo(a, b):
    summ = 0
    for i in range(a, b + 1):
        summ += i
    return summ


n = input('Введите первое число: ')
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print('Неправильно ввели!')
        n = input('Введите первое число: ')

k = input('Введите второе число: ')
while type(k) != int:
    try:
        k = int(k)
    except ValueError:
        print('Неправильно ввели!')
        k = input('Введите второе число: ')

print('Сумма ряда:', chislo(n, k))
