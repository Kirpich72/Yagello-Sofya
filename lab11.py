#var 22
import heapq
n = int(input('введите число слов (n): '))
k = int(input('введите параметр (k): '))
print((f'введите {n} слов: '))
spisok = {}
for i in range(n):
    t = (input())
    if t in spisok:
        spisok[t] += 1
    else: spisok[t] = 1
print(sorted(spisok.items(), key= lambda x: x[1], reverse=True)[:k])
print(heapq.nlargest(k, spisok.items(), key=lambda x: x[1]))
