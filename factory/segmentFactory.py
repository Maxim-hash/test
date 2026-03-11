from factory.shapeFactory import ShapeFactory
from models.segment import Segment

class SegmentFactory(ShapeFactory):
    def create_shape(self, x1, y1, x2, y2):
        return Segment(x1, y1, x2, y2)