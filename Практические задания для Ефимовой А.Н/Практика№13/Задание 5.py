# Автор: #5tepa7g

spisok_chisel = input("Введите числа через пробел: ").split()
schetchik_par = 0

# Сравниваем каждый элемент со всеми стоящими правее него
for i in range(len(spisok_chisel)):
    for j in range(i + 1, len(spisok_chisel)):
        if int(spisok_chisel[i]) == int(spisok_chisel[j]):
            schetchik_par += 1

print(f"Количество совпадающих пар: {schetchik_par}")

