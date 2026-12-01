# Автор: #5tepa7g

ip_stroka = input("Введите IP-адрес: ")
chasti_ip = ip_stroka.split(".")  # Делим строку по точкам

# Переводим строковые части в целые числа
chisla_ip = []
for chast in chasti_ip:
    chisla_ip.append(int(chast))

# Проверяем количество частей (4) и диапазон чисел (от 0 до 255)
if len(chisla_ip) == 4 and 0 <= min(chisla_ip) and max(chisla_ip) <= 255:
    print("ДА")
else:
    print("НЕТ")



