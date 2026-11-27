# Дан список размера N (N — четное число). Поменять местами его
# первый элемент со вторым, третий — с четвертым и т. д.

import random

n = int(input())

a = []

for i in range(n):
    a.append(random.randint(1, 50))
print(a)

for i in range(0, len(a), 2):
    a[i], a[i + 1] = a[i + 1], a[i]

print(a)

    


