from models.shape import Shape


class ShapeStorage:
    def __init__(self):
        self.shapes = {}
        self.next_id = 1

    def add_shape(self, shape) -> bool:
        if(isinstance(shape, Shape)):
            self.shapes[f"{self.next_id}"] = shape
            self.next_id += 1
            return True
        return False

    def get_shape(self, shape_id) -> Shape | None:
        return self.shapes.get(shape_id)

    def remove_shape(self, shape_id) -> bool:
        if self.shapes[shape_id]:
            del self.shapes[shape_id]
            return True
        return False

    def list_shapes(self) -> None:
        for shape in self.shapes.values():
            print(shape)