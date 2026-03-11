from models.shape import Shape

class Circle(Shape):
    def __init__(self, center, radius):
        super().__init__()
        self.center = center
        self.radius = radius

    def __str__(self):
        return f"Circle(id={self.id}, center={self.center}, radius={self.radius})"