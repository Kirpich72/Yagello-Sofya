# был использован gemini для генерации списка expenses
surname = 'Ягелло'
glasnie = set('уеыаоэяиюё')
var = ((sum(1 for i in surname if i.lower() in glasnie))*15)%17
print('вариант:', var)
expenses = [
    ("еда", 450),
    ("транспорт", 80),
    ("еда", 1230.50),
    ("подписки", 299),
    ("кафе", 340),
    ("транспорт", 120),
    ("еда", 615),
    ("подписки", 599),
    ("кафе", 480.50),
    ("здоровье", 890),
]
def sum_spendings(spisok):
    slovar = {}
    for key, value in expenses:
        slovar[key] = slovar.get(key, 0) + value
    return slovar
print(sum_spendings(expenses))
