# Написать программу, подсчитывающую количество цифр числа, используя для этого функцию.
def count_digits(n):
    if n == 0:
        return 1
    if n < 0:
        n = abs(n)
    count = 0
    while n > 0:
        n //= 10
        count += 1
    return count


num = int(input('Введите целое число: '))
print('Количество цифр в числе:', count_digits(num))
