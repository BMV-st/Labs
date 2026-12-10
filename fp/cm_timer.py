"""Контекстные менеджеры для замера времени."""
import time
from contextlib import contextmanager


class cm_timer_1:
    """Через класс: __enter__ / __exit__."""

    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start
        print(f"time: {elapsed:.2f}")
        return False  # не подавляем исключения


@contextmanager
def cm_timer_2():
    """Через contextlib.contextmanager."""
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"time: {elapsed:.2f}")


if __name__ == "__main__":
    with cm_timer_1():
        time.sleep(1.5)

    with cm_timer_2():
        time.sleep(1.5)
