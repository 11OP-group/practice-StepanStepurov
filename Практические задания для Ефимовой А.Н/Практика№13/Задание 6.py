# Автор: #5tepa7g

spisok_chisel =

spisok_chisel = 17  # Заменяем второй элемент на 17
spisok_chisel.extend()  # Добавляем 4, 5, 6 в конец
spisok_chisel.pop(0)  # Удаляем первый элемент
spisok_chisel.extend(spisok_chisel.copy())  # Удваиваем список
spisok_chisel.insert(3, 25)  # Вставляем 25 на 3-й индекс

print(spisok_chisel)  # Выводим результат
