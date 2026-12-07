class Rectangle:
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Стороны прямоугольника должны быть положительными")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor):
        if factor <= 0:
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        self.width *= factor
        self.height *= factor

    def __str__(self):
        return f"Прямоугольник {self.width}×{self.height}"
