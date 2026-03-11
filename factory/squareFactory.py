from factory.shapeFactory import ShapeFactory
from models.square import Square

class SquareFactory(ShapeFactory):
    def create_shape(self, x, y, side) -> Square:
        if int(side) <= 0:
            print("Side length must be positive.")
            return None
        
        return Square(x, y, side)