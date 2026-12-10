"""Генератор случайных чисел. Вариант G4: с накоплением (невозрастающее/неубывающее)."""
import random


def gen_random(num_count, begin, end):
    """Выдаёт num_count чисел в диапазоне [begin, end], каждое следующее >= предыдущего."""
    current = random.randint(begin, end)
    for _ in range(num_count):
        # следующее число — не меньше текущего, но не больше end
        current = random.randint(current, end)
        yield current


if __name__ == "__main__":
    result = list(gen_random(10, 1, 3))
    print(result)
    # проверка: последовательность должна быть неубывающей
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1))
    print("Последовательность неубывающая:", all(result[i] <= result[i + 1] for i in range(len(result) - 1)))