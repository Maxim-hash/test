from models.shape import Shape

class Square(Shape):
    def __init__(self, x, y, side_length):
        super().__init__("Square")
        self.x = x
        self.y = y
        self.side_length = side_length

    def __str__(self):
        return f"{self.name}(down left({self.x}, {self.y}), side length={self.side_length})"