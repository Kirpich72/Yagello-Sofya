# var 22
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
print("метод 1 (через sorted) работает за O(n log n) -> \n O(n) тратится на создание словаря (слово - его кол-во) \n но далее полная сортировка всех n элементов занимает O(n log n), а срез - O(k)")
print(sorted(spisok.items(), key= lambda x: x[1], reverse=True)[:k])
print('метод 2 (через модуль heapq и функцию nlargest) работает за O(n log k) -> \n O(n) тратится на создание словаря (слово - его кол-во) \n алгоритм держит в памяти очередь только из k элементов и прогоняет через нее n элементов (обновление очереди занимает O(log k))')
print(heapq.nlargest(k, spisok.items(), key=lambda x: x[1]))
print('Итог: если k - маленькое число, то выгоднее использовать nlargest, если же k и n близки по значению, то лучше использовать sorted т.к. он работает быстрее за счет оптимизации на C внутри питона')
