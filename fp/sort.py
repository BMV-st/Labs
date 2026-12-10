"""Сортировка по модулю в порядке убывания."""
from functools import cmp_to_key

data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]


def _abs_compare(a, b):
    """Компаратор: сравниваем по |a|, при равенстве — по значению (для стабильности)."""
    if abs(a) > abs(b):
        return -1
    if abs(a) < abs(b):
        return 1
    return 0


if __name__ == "__main__":
    # Способ 1: с lambda (одна строка)
    result = sorted(data, key=lambda x: abs(x), reverse=True)
    print(result)

    # Способ 2: без lambda, через functools.cmp_to_key
    result_without_lambda = sorted(data, key=cmp_to_key(_abs_compare))
    print(result_without_lambda)