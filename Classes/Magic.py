from abc import ABC, abstractmethod

class Magic(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def cast(self, is_first_animation, frame, animation_player):
        # Override
        pass