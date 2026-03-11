from factory.shapeFactory import ShapeFactory
from models.segment import Segment

class SegmentFactory(ShapeFactory):
    def create_shape(self, x1, y1, x2, y2) -> Segment:
        if x1 == x2 and y1 == y2:
            print("Segment cannot be a point.")
            return None
        
        return Segment(x1, y1, x2, y2)