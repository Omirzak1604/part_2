def create_file(name, text):
    try:
        with open(name, "x", encoding="utf-8") as file:
            file.write(text)

        print(f"файл{name} успешно создан!")

    except FileExistsError:
        print("Ошибка: такой файл уже существует!")

create_file("document.txt", "Hellow, World!")

    