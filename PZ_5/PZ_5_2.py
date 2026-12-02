
# Описать функцию TrianglePS(параметры), вычисляющую по стороне a равностороннего треугольника его периметр P = 3*a и площадь S = a^2 * √3/4. 
# С помощью этой функции найти периметры и площади трех равносторонних треугольников с данными сторонами.
def TrianglePS(a):
    p = 3 * a
    s = (a ** 2 * 3 ** 0.5) / 4
    return round(p, 2), round(s, 2)


n = input('Введите сторону 1-го треугольника: ')
while type(n) != float:
    try:
        n = float(n)
    except ValueError:
        print('Неправильно ввели!')
        n = input('Введите сторону 1-го треугольника: ')

k = input('Введите сторону 2-го треугольника: ')
while type(k) != float:
    try:
        k = float(k)
    except ValueError:
        print('Неправильно ввели!')
        k = input('Введите сторону 2-го треугольника: ')

m = input('Введите сторону 3-го треугольника: ')
while type(m) != float:
    try:
        m = float(m)
    except ValueError:
        print('Неправильно ввели!')
        m = input('Введите сторону 3-го треугольника: ')

p1, s1 = TrianglePS(n)
p2, s2 = TrianglePS(k)
p3, s3 = TrianglePS(m)

print(f'Треугольник 1: P = {p1}, S = {s1}')
print(f'Треугольник 2: P = {p2}, S = {s2}')
print(f'Треугольник 3: P = {p3}, S = {s3}')
