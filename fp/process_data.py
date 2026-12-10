"""Задача 7: обработка data_light.json."""
import json
import sys

from .print_result import print_result
from .cm_timer import cm_timer_1, cm_timer_2
from .unique import Unique
from .gen_random import gen_random

NAME_FIELD = "job-name"

path = sys.argv[1] if len(sys.argv) > 1 else "fp/data_light.json"

with open(path, encoding="utf-8") as f:
    data = json.load(f)

if isinstance(data, dict) and "items" in data:
    data = data["items"]


@print_result
def f1(arg):
    """Уникальные вакансии по job-name, сортировка без учёта регистра."""
    return sorted(
        {v[NAME_FIELD].lower(): v for v in reversed(arg)}.values(),
        key=lambda v: v[NAME_FIELD].lower(),
    )


@print_result
def f2(arg):
    """Только вакансии, начинающиеся со слова «программист»."""
    return list(filter(lambda v: v[NAME_FIELD].lower().startswith('программист'), arg))


@print_result
def f3(arg):
    """Добавляем поле skill к каждой вакансии."""
    return list(map(lambda v: {**v, 'skill': 'с опытом Python'}, arg))


@print_result
def f4(arg):
    """Добавляем зарплату от 100 000 до 200 000 руб."""
    salaries = gen_random(len(arg), 100000, 200000)
    return [{**v, 'salary': sal} for v, sal in zip(arg, salaries)]


if __name__ == '__main__':
    # --- Цепочка f1 → f2 → f3 → f4 под cm_timer_1 (класс) ---
    with cm_timer_1():
        result_f3 = f3(f2(f1(data)))
        f4(result_f3)

    # --- Сохранение промежуточного результата f3 под cm_timer_2 (contextlib) ---
    with cm_timer_2():
        with open('vacancies_with_skill.json', 'w', encoding='utf-8') as f:
            json.dump(result_f3, f, ensure_ascii=False, indent=2)

    # --- Чтение сохранённого файла под cm_timer_2 ---
    with cm_timer_2():
        with open('vacancies_with_skill.json', encoding='utf-8') as f:
            saved = json.load(f)


    print(f"\nСохранено вакансий в файл: {len(saved)}")
