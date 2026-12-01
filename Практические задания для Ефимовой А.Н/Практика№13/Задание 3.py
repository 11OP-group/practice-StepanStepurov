# Автор: #5tepa7g

put_fayla = input("Введите полный путь к файлу: ")
chasti_puti = put_fayla.split("\\")  # Разбиваем строку по экранированному слэшу

print("\n".join(chasti_puti))  # Выводим каждый элемент с новой строки

