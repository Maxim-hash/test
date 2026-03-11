from models.shape import Shape

class Square(Shape):
    def __init__(self, x1, y1, side_length):
        super().__init__()
        self.x1 = x1
        self.y1 = y1
        self.side_length = side_length

    def __str__(self):
        return f"Square(id={self.id}, down left({self.x1}, {self.y1}), side length={self.side_length})"