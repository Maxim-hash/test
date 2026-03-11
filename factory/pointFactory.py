from factory.shapeFactory import ShapeFactory
from models.point import Point

class PointFactory(ShapeFactory):
    def create_shape(self, x, y) -> Point:
        return Point(x, y)