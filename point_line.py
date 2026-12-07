import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def __str__(self):
        return f"Point({self.x}, {self.y})"


class Line:
    def __init__(self, start, end):
        if not isinstance(start, Point) or not isinstance(end, Point):
            raise TypeError("Отрезок должен задаваться двумя объектами Point")

        self.start = start
        self.end = end

    def length(self):
        dx = self.end.x - self.start.x
        dy = self.end.y - self.start.y
        return math.sqrt(dx ** 2 + dy ** 2)

    def move(self, dx, dy):
        self.start.move(dx, dy)

        if self.end is not self.start:
            self.end.move(dx, dy)

    def __str__(self):
        return f"Line({self.start}, {self.end})"
