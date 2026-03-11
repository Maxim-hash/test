from models.shape import Shape

class Circle(Shape):
    def __init__(self, x, y, radius):
        super().__init__("Circle")
        self.x = x
        self.y = y
        self.radius = radius

    def __str__(self):
        return f"{self.name}(center=({self.x}, {self.y}), radius={self.radius})"