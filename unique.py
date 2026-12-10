"""Итератор Unique. Вариант U4: уникальные элементы в обратном порядке."""


class Unique:
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get("ignore_case", False)
        # сохраняем исходные данные (для генератора — материализуем)
        self._items = list(items)
        self._seen = set()
        self._index = len(self._items) - 1  # идём с конца

    def _key(self, value):
        """Ключ для сравнения на уникальность."""
        if self.ignore_case and isinstance(value, str):
            return value.lower()
        return value

    def __iter__(self):
        return self

    def __next__(self):
        while self._index >= 0:
            value = self._items[self._index]
            self._index -= 1
            key = self._key(value)
            if key not in self._seen:
                self._seen.add(key)
                return value
        raise StopIteration


if __name__ == "__main__":
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print("U4 (числа, обратный порядок):", list(Unique(data)))

    data = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print("U4 (строки, регистр важен):", list(Unique(data)))
    print("U4 + ignore_case:", list(Unique(data, ignore_case=True)))

    # генератор как вход
    from .gen_random import gen_random
    print("U4 на генераторе:", list(Unique(gen_random(10, 1, 3))))