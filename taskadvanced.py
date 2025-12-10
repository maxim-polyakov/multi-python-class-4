from typing import Union, Optional
import Rectangle
def create_rectangle(width: Union[int, float], height: Union[int, float]) -> Optional[Rectangle.Rectangle]:
    """
    Фабричная функция для создания прямоугольника с обработкой ошибок.

    Args:
        width (Union[int, float]): Ширина прямоугольника.
        height (Union[int, float]): Высота прямоугольника.

    Returns:
        Optional[Rectangle]: Объект Rectangle или None, если создание не удалось.

    Examples:
        >>> create_rectangle(5, 3)
        Rectangle(5.0, 3.0)
        >>> create_rectangle(-1, 3)
        None
    """
    try:
        return Rectangle.Rectangle(width, height)
    except (TypeError, ValueError) as e:
        print(f"Ошибка при создании прямоугольника: {e}")
        return None


# Демонстрация работы класса
if __name__ == "__main__":
    print("Демонстрация работы класса Rectangle")
    print("=" * 50)

    # Создание корректных прямоугольников
    print("1. Корректные прямоугольники:")
    print("-" * 30)

    # Прямоугольник с целыми числами
    rect1 = Rectangle.Rectangle(5, 3)
    print(f"Прямоугольник 1: {rect1}")
    print(f"Площадь: {rect1.area()}")
    print(f"Периметр: {rect1.perimeter()}")
    print()

    # Прямоугольник с дробными числами
    rect2 = Rectangle.Rectangle(4.5, 2.5)
    print(f"Прямоугольник 2: {rect2}")
    print(f"Площадь: {rect2.area()}")
    print(f"Периметр: {rect2.perimeter()}")
    print()

    # Прямоугольник, созданный через фабричную функцию
    print("2. Создание через фабричную функцию:")
    print("-" * 30)
    rect3 = create_rectangle(7, 2)
    if rect3:
        print(f"Успешно создан: {rect3}")
        print(f"Площадь: {rect3.area()}")
    print()

    # Тестирование обработки ошибок
    print("3. Тестирование обработки ошибок:")
    print("-" * 30)

    test_cases = [
        ("отрицательная ширина", -5, 3),
        ("отрицательная высота", 5, -3),
        ("нулевая ширина", 0, 3),
        ("нулевая высота", 5, 0),
        ("строка вместо числа", "5", 3),
        ("список вместо числа", [5], 3),
        ("корректные значения", 10, 2),
    ]

    for description, w, h in test_cases:
        print(f"Тест: {description} ({w}, {h})")
        try:
            rect = Rectangle.Rectangle(w, h)
            print(f"  ✓ Успешно создан: {rect}")
            print(f"  Площадь: {rect.area()}, Периметр: {rect.perimeter()}")
        except (TypeError, ValueError) as e:
            print(f"  ✗ Ошибка: {e}")
        print()

    # Дополнительные операции
    print("4. Дополнительные операции:")
    print("-" * 30)

    # Создание квадрата (частный случай прямоугольника)
    square = Rectangle.Rectangle(4, 4)
    print(f"Квадрат 4x4: {square}")
    print(f"Площадь квадрата: {square.area()}")
    print(f"Периметр квадрата: {square.perimeter()}")

    print("=" * 50)
