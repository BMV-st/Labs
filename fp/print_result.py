"""Декоратор print_result."""
import functools


""" def print_result(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, dict):
            for k, v in result.items():
                print(f"{k} = {v}")
        elif isinstance(result, list):
            for item in result:
                print(item)
        else:
            print(result)
        return result
    return wrapper """

def print_result(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, dict):
            for k, v in result.items():
                print(f"{k} = {v}")
        elif isinstance(result, list):
            for item in result:
                if isinstance(item, dict):
                    # Печатаем словарь построчно k = v
                    for k, v in item.items():
                        print(f"{k} = {v}")
                    print("-" * 40)   # разделитель между вакансиями
                else:
                    print(item)
        else:
            print(result)
        return result
    return wrapper


@print_result
def test_1():
    return 1


@print_result
def test_2():
    return "iu5"


@print_result
def test_3():
    return {"a": 1, "b": 2}


@print_result
def test_4():
    return [1, 2]


if __name__ == "__main__":
    print("!!!!!!!!")
    test_1()
    test_2()
    test_3()
    test_4()
