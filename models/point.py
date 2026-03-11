from models.shape import Shape

class Point(Shape):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point(id={self.id}, x={self.x}, y={self.y})"