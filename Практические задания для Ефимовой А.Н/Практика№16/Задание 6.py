# Автор: #5tepa7g

# Считываем ID сотрудников из трех отделов во множества
otdel1 = set(map(int, input().split()))
otdel2 = set(map(int, input().split()))
otdel3 = set(map(int, input().split()))

# Формируем полный список ID (0-10) и объединяем пришедших
vse_id = set(range(11))
prishli = otdel1 | otdel2 | otdel3

# Находим отсутствующих через разность множеств и сортируем
prizraki = sorted(vse_id - prishli)

# Выводим результат
print(*prizraki)
