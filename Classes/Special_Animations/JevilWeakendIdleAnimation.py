from Classes.Special_Animations.SleepAnimation import SleepAnimation
import math

class JevilWeakendIdleAnimation(SleepAnimation): # inherit from SleepAnimation for dynamic change from idle to sleep animation
    def __init__(self, animation, width, height, sleep_status_x_offset_factor, sleep_status_y_offset_factor, x_offset_factor, y_offset_factor, levitation_speed = 9):
        super().__init__(animation, width, height, sleep_status_x_offset_factor, sleep_status_y_offset_factor, x_offset_factor, y_offset_factor, 0)
        self.y_offset = 0
        self.og_y = self.y
        self.levitation_speed = get_levitation_speed(levitation_speed)
        self.is_idle = True
        
    def switch(self):
        from Utils.Animation import get_animation
        if self.is_idle:
            self.is_idle = False
            self.animation = get_animation("Sprites/Enemies/Jevil/weakend+sleep")
        else:
            self.is_idle = True
            self.animation = get_animation("Sprites/Enemies/Jevil/weakend")

    def play(self):
        self.y_offset += self.levitation_speed
        self.y_offset = 0 if self.y_offset == 360 else self.y_offset
        self.y = self.og_y + math.sin(math.radians(self.y_offset)) * 8
        super().play()

def get_levitation_speed(index):    
    divisors = set()
    for i in range(1, int(math.sqrt(360)) + 1):
        if 360 % i == 0:
            divisors.add(i)
            if i > 2:
                divisors.add(360 // i)
                
    return 0 if index <= 0 else sorted(divisors)[index - 1] if index < len(divisors) else sorted(divisors)[len(divisors) - 1]