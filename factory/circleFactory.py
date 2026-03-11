from factory.shapeFactory import ShapeFactory
from models.circle import Circle

class CircleFactory(ShapeFactory):
    def create_shape(self, x, y, radius) -> Circle:
        if int(radius) <= 0:
            print("Radius must be positive.")
            return None
        
        return Circle(x, y, radius)