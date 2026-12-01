# Автор: #5tepa7g

spisok_chisel = [2, 6, 3, 14, 10, 4, 11, 16, 12, 5, 4, 16, 1, 0, 8, 16, 10, 10, 8, 5, 1, 11, 10, 10, 12, 0, 0, 6, 14, 8, 2, 12, 14, 5, 6, 12, 1, 2, 10, 14, 9, 1, 15, 1, 2, 14, 16, 6, 7, 5]

print(len(spisok_chisel))  # Длина списка
print(spisok_chisel[-1])  # Последний элемент
print(spisok_chisel[::-1])  # Разворот списка срезом

# Проверка наличия чисел 5 и 17
if 5 in spisok_chisel and 17 in spisok_chisel:
    print("YES")
else:
    print("NO")

print(spisok_chisel[1:-1])  # Список без первого и последнего элементов


