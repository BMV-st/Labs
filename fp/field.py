"""Генератор field: извлечение полей из списка словарей."""


def field(items, *args):
    assert len(args) > 0, "Нужен хотя бы один ключ"

    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {k: item[k] for k in args if k in item and item[k] is not None}
            if result:  # не пустой — хотя бы одно поле не None
                yield result


if __name__ == "__main__":
    # Список изданий: журнал, книга, учебник, а также издание с отсутствующими полями
    editions = [
        {
            "type": "magazine",
            "title": "Наука и жизнь",
            "author": "Редколлегия",
            "year": 2024,
            "pages": 120,
            "issue": 5,
            "periodicity": "ежемесячно",
        },
        {
            "type": "book",
            "title": "Мастер и Маргарита",
            "author": "Булгаков М.А.",
            "year": 1967,
            "pages": 480,
            "genre": "роман",
            "isbn": "978-5-17-123456-7",
        },
        {
            "type": "textbook",
            "title": "Алгебра 9 класс",
            "author": "Макарычев Ю.Н.",
            "year": 2020,
            "pages": 350,
            "subject": "Математика",
            "level": "школа",
        },
        {
            # Издание с частично отсутствующими полями — проверяем пропуск None
            "type": "book",
            "title": "Без года и страниц",
            "author": None,
            "year": None,
            "pages": None,
        },
    ]

    print("=== Один аргумент: названия изданий ===")
    for title in field(editions, "title"):
        print(f"  {title}")

    print("\n=== Один аргумент: годы издания (None пропускается) ===")
    for year in field(editions, "year"):
        print(f"  {year}")

    print("\n=== Два аргумента: {title, year} ===")
    for item in field(editions, "title", "year"):
        print(f"  {item}")

    print("\n=== Три аргумента: {title, author, pages} ===")
    for item in field(editions, "title", "author", "pages"):
        print(f"  {item}")

    print("\n=== Проверка: все поля None -> элемент пропускается целиком ===")
    # У последнего издания author=None, year=None, pages=None -> не попадёт в вывод
    for item in field(editions, "author", "year", "pages"):
        print(f"  {item}")