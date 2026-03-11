from abc import ABC, abstractmethod
import uuid

class Shape(ABC):
    def __init__(self):
        self.id = uuid.uuid4()

    @abstractmethod
    def __str__(self):
        pass