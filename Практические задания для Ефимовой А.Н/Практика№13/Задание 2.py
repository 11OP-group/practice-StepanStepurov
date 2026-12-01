# Автор: #5tepa7g

kolichestvo_strok = int(input("Введите количество строк: "))
vse_simvoly = []

for i in range(kolichestvo_strok):
    stroka = input("Введите строку: ")
    vse_simvoly.extend(stroka)  # Добавляем каждый символ строки в список

print(f"Список всех символов: {vse_simvoly}")
