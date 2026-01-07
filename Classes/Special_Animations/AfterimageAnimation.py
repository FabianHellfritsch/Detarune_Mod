from Classes.Special_Animations.LevitationAnimation import LevitationAnimation
from Classes.Special_Animations.SleepAnimation import SleepAnimation
from Classes.Animation import Animation

import random
import pygame

class Afterimage:
    def __init__(self, afterimage, x, y, direction):
        self.og_alpha = afterimage.get_alpha()
        self.afterimage = afterimage
        self.x = x
        self.y = y
        self.direction = direction

    def move(self, speed, afterimage_total, position, og_delay, curr_delay):
        from Utils.Animation import show

        dirs = [
            (0,  -1),
            (1/3,  -2/3),
            (2/3,  -1/3),
            (1,  0),
            (2/3, 1/3),
            (1/3, 2/3),
            (0, 1),
            (-1/3, 2/3),
            (-2/3, 1/3),
            (-1,  0),
            (-2/3,  -1/3),
            (-1/3,  -2/3),
        ]
        direction = self.direction % 12  
        dx, dy = dirs[direction]
        self.x += dx * speed
        self.y += dy * speed
        self.afterimage.set_alpha((self.og_alpha - self.og_alpha / afterimage_total / og_delay * (position * og_delay + (3 - curr_delay))) / 2)
        show(self.afterimage, (self.x, self.y))

class AfterimageAnimationBase:
    def __init__(self, afterimage_amount=7, afterimage_speed=8, afterimage_spawn_delay=2, has_random_afterimages=False, afterimage_direction_min=0, afterimage_direction_max=11, **kwargs):
        super().__init__(**kwargs)
        self.afterimage_amount = afterimage_amount
        self.afterimage_speed = afterimage_speed
        self.after_image_spawn_delay = afterimage_spawn_delay
        self.og_after_image_spawn_delay = afterimage_spawn_delay
        self.has_random_afterimages = has_random_afterimages
        self.afterimage_direction_min = afterimage_direction_min
        self.afterimage_direction_max = afterimage_direction_max
        self.afterimages = []
    
    def play(self):
        afterimage = Afterimage(pygame.transform.scale(self.animation[self.sprite_index], (self.width, self.height)), self.x, self.y, 3 if not self.has_random_afterimages else random.randint(self.afterimage_direction_min, self.afterimage_direction_max))
        if self.after_image_spawn_delay == 0:
            self.afterimages.insert(0, afterimage)
            self.after_image_spawn_delay = self.og_after_image_spawn_delay
        if len(self.afterimages) > self.afterimage_amount:
            self.afterimages.pop(-1)
        for i in range(len(self.afterimages)).__reversed__():
            self.afterimages[i].move(self.afterimage_speed, self.afterimage_amount, i, self.og_after_image_spawn_delay, self.after_image_spawn_delay)
        super().play()
        self.after_image_spawn_delay -= 1

    def reset(self):
        self.after_image_spawn_delay = self.og_after_image_spawn_delay
        self.afterimages = []
        super().reset()

class AfterimageLevitationAnimation(AfterimageAnimationBase, LevitationAnimation):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def play(self):
        super().play()

    def reset(self):
        super().reset()

class AfterimageAnimation(AfterimageAnimationBase, Animation):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class AfterimageSleepAnimation(AfterimageAnimationBase, SleepAnimation):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
