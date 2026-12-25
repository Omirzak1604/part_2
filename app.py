import os

def create_file(): # Создаем функию def

    name = input("Введите название файла: ").strip() # Вводим название файла

    content = input("Введите содержимое файла: ") # Вводим содержимое файла, то есть текст

    content = content.replace("\\n", "\n").strip
    print(content)

    print("\nВыберите формат:") # Выводим форматы для примера
    print("1. TXT")
    print("2. MD")
    print("3. CSV")

    choice = input("Ваш выбор: ").strip() # Выбираем формат из трех

    formats = {
        "1": ".txt",
        "2": ".md",
        "3": ".csv"
    }

    if choice not in formats: # вводим  на проверку в случае ошибки 
        print("Ошибка: неизвестный формат!") 
        return

    extension = formats[choice]

    if not name:
        print("Ошибка: название файла не может быть пустым!")#Проверка на ошибку
        return

    
    if os.path.splitext(name)[1]:
        print("Не указывать расширение файла!")# Предупреждение в случает если указали формат
        return

    filename = name + extension

    try: # Команда для ввода названия файла в виде текста

        with open(filename, "x", encoding="utf-8") as file:
            file.write(content)

        print(f"\nФайл {filename} успешно создан!")

    except FileExistsError:
        print("Ошибка: такой файл уже существует!")

    

    except OSError as error: # Обработка возможных ошибок
        print(f"Ошибка операционной системы: {error}")


create_file()