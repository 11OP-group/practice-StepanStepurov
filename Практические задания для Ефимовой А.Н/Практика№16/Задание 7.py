# Автор: #5tepa7g

# Координаты агента и безопасные точки
agent = (2, 2)
points = {(1, 1), (5, 5), (0, 3)}

# Берем большое число для старта поиска минимума
min_rast = 1000
otvet = None

# Проверяем каждую точку циклом
for p in points:
    rast = abs(agent[0] - p[0]) + abs(agent[1] - p[1])
    if rast < min_rast:
        min_rast = rast
        otvet = p

# Выводим ближайшую точку
print(otvet)
