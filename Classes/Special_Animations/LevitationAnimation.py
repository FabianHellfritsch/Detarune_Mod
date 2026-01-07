from Classes.Animation import Animation
import math

class LevitationAnimation(Animation):
    def __init__(self, levitation_speed=9, levitation_range=8, **kwargs):
        super().__init__(**kwargs)
        self.levitation_speed = get_levitation_speed(levitation_speed)
        self.levitation_range = levitation_range
        self.y_offset = 0
        self.og_y = self.y

    def play(self):
        self.y_offset += self.levitation_speed
        self.y_offset = 0 if self.y_offset == 360 else self.y_offset
        self.y = self.og_y + math.sin(math.radians(self.y_offset)) * self.levitation_range
        super().play()
        
    def reset(self):
        self.y_offset = 0
        super().reset()

def get_levitation_speed(index):    
    divisors = set()
    for i in range(1, int(math.sqrt(360)) + 1):
        if 360 % i == 0:
            divisors.add(i)
            if i > 2:
                divisors.add(360 // i)
                
    return 0 if index <= 0 else sorted(divisors)[index - 1] if index < len(divisors) else sorted(divisors)[len(divisors) - 1]

