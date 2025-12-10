from typing import List


def filter_even_numbers(numbers: List[int]) -> List[int]:
    """
    Фильтрует список целых чисел, оставляя только чётные числа.

    Функция принимает список целых чисел и возвращает новый список,
    содержащий только те элементы исходного списка, которые являются
    чётными числами. Исходный список при этом не изменяется.

    Args:
        numbers (List[int]): Список целых чисел для фильтрации.

    Returns:
        List[int]: Новый список, содержащий только чётные числа
        из исходного списка.

    Raises:
        TypeError: Если входной аргумент не является списком.

    Examples:
        >>> filter_even_numbers([1, 2, 3, 4, 5, 6])
        [2, 4, 6]

        >>> filter_even_numbers([10, 15, 20, 25])
        [10, 20]

        >>> filter_even_numbers([])
        []

        >>> filter_even_numbers([1, 3, 5, 7])
        []
    """
    # Проверка типа входного аргумента (опционально, но рекомендуется)
    if not isinstance(numbers, list):
        raise TypeError("Аргумент должен быть списком")

    # Фильтрация чётных чисел с использованием спискового включения
    return [num for num in numbers if num % 2 == 0]


# Альтернативная реализация с использованием функции filter()
def filter_even_numbers_alternative(numbers: List[int]) -> List[int]:
    """
    Альтернативная реализация с использованием функции filter().

    Args:
        numbers (List[int]): Список целых чисел для фильтрации.

    Returns:
        List[int]: Список чётных чисел.
    """
    return list(filter(lambda x: x % 2 == 0, numbers))


# Примеры использования функции
if __name__ == "__main__":
    # Тестирование основной функции
    test_cases = [
        [1, 2, 3, 4, 5, 6],
        [10, 15, 20, 25],
        [],
        [1, 3, 5, 7],
        [0, -2, -3, -4, -5],
        [2, 4, 6, 8]
    ]

    print("Тестирование функции filter_even_numbers:")
    print("-" * 50)

    for test in test_cases:
        result = filter_even_numbers(test)
        print(f"Входные данные: {test}")
        print(f"Результат:      {result}")
        print(f"Исходный список не изменился: {test}")
        print("-" * 50)

    # Демонстрация работы альтернативной реализации
    print("\nАльтернативная реализация (с filter):")
    test_list = [1, 2, 3, 4, 5, 6]
    print(f"filter_even_numbers_alternative({test_list}) = {filter_even_numbers_alternative(test_list)}")