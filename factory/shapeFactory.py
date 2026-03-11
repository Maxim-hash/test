from abc import ABC, abstractmethod

class ShapeFactory(ABC):
    @abstractmethod
    def create_shape(self, *args, **kwargs):
        pass