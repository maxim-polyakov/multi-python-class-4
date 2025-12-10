def is_even(number: int) -> bool:
    """
    Проверяет, является ли число чётным.

    Args:
        number (int): Целое число для проверки на чётность.

    Returns:
        bool: True если число чётное, False если число нечётное.

    Examples:
        >>> is_even(4)
        True
        >>> is_even(7)
        False
        >>> is_even(0)
        True
    """
    return number % 2 == 0


# Примеры использования функции
if __name__ == "__main__":
    # Тестирование функции
    print(f"is_even(10) = {is_even(10)}")  # True
    print(f"is_even(15) = {is_even(15)}")  # False
    print(f"is_even(0) = {is_even(0)}")  # True
    print(f"is_even(-3) = {is_even(-3)}")  # False
    print(f"is_even(-4) = {is_even(-4)}")  # True