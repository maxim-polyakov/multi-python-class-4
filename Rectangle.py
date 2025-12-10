from typing import Union, Optional


class Rectangle:
    """
    Класс, представляющий прямоугольник.

    Этот класс позволяет создавать прямоугольники с заданными шириной и высотой,
    а также вычислять их площадь и периметр.

    Attributes:
        width (float): Ширина прямоугольника.
        height (float): Высота прямоугольника.

    Examples:
        >>> rect = Rectangle(5.0, 3.0)
        >>> rect.area()
        15.0
        >>> rect.perimeter()
        16.0
    """

    def __init__(self, width: float, height: float) -> None:
        """
        Инициализирует новый объект прямоугольника.

        Args:
            width (float): Ширина прямоугольника. Должна быть положительным числом.
            height (float): Высота прямоугольника. Должна быть положительным числом.

        Raises:
            TypeError: Если ширина или высота не являются числами (int или float).
            ValueError: Если ширина или высота меньше или равны нулю.

        Examples:
            >>> rect = Rectangle(4.5, 2.3)
            >>> rect.width
            4.5
            >>> rect.height
            2.3
        """
        # Проверка типов с помощью isinstance
        if not isinstance(width, (int, float)):
            raise TypeError(f"Ширина должна быть числом, получен {type(width).__name__}")
        if not isinstance(height, (int, float)):
            raise TypeError(f"Высота должна быть числом, получен {type(height).__name__}")

        # Преобразование int в float для единообразия
        width = float(width)
        height = float(height)

        # Проверка на положительные значения
        if width <= 0:
            raise ValueError(f"Ширина должна быть положительной, получено {width}")
        if height <= 0:
            raise ValueError(f"Высота должна быть положительной, получено {height}")

        # Сохранение атрибутов
        self.width = width
        self.height = height

    def area(self) -> float:
        """
        Вычисляет площадь прямоугольника.

        Returns:
            float: Площадь прямоугольника, вычисляемая как width * height.

        Examples:
            >>> rect = Rectangle(5.0, 3.0)
            >>> rect.area()
            15.0
        """
        return self.width * self.height

    def perimeter(self) -> float:
        """
        Вычисляет периметр прямоугольника.

        Returns:
            float: Периметр прямоугольника, вычисляемый как 2 * (width + height).

        Examples:
            >>> rect = Rectangle(5.0, 3.0)
            >>> rect.perimeter()
            16.0
        """
        return 2 * (self.width + self.height)

    def __str__(self) -> str:
        """
        Возвращает строковое представление прямоугольника.

        Returns:
            str: Строковое представление в формате "Rectangle(width x height)".
        """
        return f"Rectangle({self.width} x {self.height})"

    def __repr__(self) -> str:
        """
        Возвращает формальное строковое представление для отладки.

        Returns:
            str: Строковое представление в формате "Rectangle(width, height)".
        """
        return f"Rectangle({self.width}, {self.height})"