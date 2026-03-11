from factory.shapeFactory import ShapeFactory
from models.square import Square

class SquareFactory(ShapeFactory):
    def create_shape(self, x, y, side):
        return Square(x, y, side)