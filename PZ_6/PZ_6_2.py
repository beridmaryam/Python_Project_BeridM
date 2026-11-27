#Дан список размера N. Найти номер его первого локального минимума
# (локальный минимум — это элемент, который меньше любого из своих соседей).

import random

n = int(input())

a = []

for i in range(n):
    a.append(random.randint(1, 50))
print(a)

for i in range(1, len(a) - 1):
    if a[i - 1] > a[i] < a[i + 1]:
        print(i+1)
        break



    


