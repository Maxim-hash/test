from factory.shapeFactory import ShapeFactory
from models.circle import Circle

class CircleFactory(ShapeFactory):
    def create_shape(self, x, y, radius):
        return Circle(x, y, radius)