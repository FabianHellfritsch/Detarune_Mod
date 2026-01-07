from Classes.Animation import Animation
from Utils.Sounds import jevil_hurt_sound1, jevil_hurt_sound2, jevil_hurt_sound_frame
import random

class JevilHurtAnimation(Animation):
    def __init__(self, head_left, head, head_right, body, chain):
        super().__init__(not None, body.get_width(), body.get_height(), sound=[jevil_hurt_sound1, jevil_hurt_sound2], sound_frame = jevil_hurt_sound_frame)
        self.head_x = 0
        self.head_y = 0
        self.head_left = head_left
        self.head = head
        self.head_right = head_right
        self.body = body
        self.chain = chain
        self.move_right = True
        self.momentum = 170
        self.og_momentum = self.momentum
        self.head_x_after = 0

    def play(self):
        from Utils.Animation import show
        
        if self.frame == 0:
            random.choice(self.sound).play()

        # Use momentum to move the head
        if self.momentum:
            if self.move_right:
                self.head_x += self.momentum
            else:
                self.head_x -= self.momentum
        elif self.head_x != 0:
            # If there is no momentum then bring the head in its original position within 2 frames
            self.head_x -= self.head_x_after / 2
            if not self.head_x:
                self.player = False

        # Change direction of the head
        if self.head_x > 25:
            self.move_right = False
        elif self.head_x < -25:
            self.move_right = True

        # Calculate y of the head from x
        if self.head_x > 0:
            self.head_y = self.head_x * -1
        else:
            self.head_y = self.head_x

        # Decrease momentum after each frame to slow down the head movement
        if self.momentum > self.og_momentum / 16:
            self.momentum -= self.og_momentum / 16
        else:
            # If momentum is less than 10 set head_x_after to reset the head to its initial position
            self.momentum = 0
            if not self.head_x_after:
                self.head_x_after = self.head_x

        # Show 4 chains based on the head position
        for i in range(0, 101, 25):
            self.show_chain(i) 
        
        # Show the body and the head
        show(self.body, (self.x, self.y))

        if self.head_x > 30:
            show(self.head_right, (self.x + self.body.get_width() * 0.2 + self.head_x, self.y - self.head_right.get_height() * 0.7 + self.head_y))
        elif self.head_x < -30:
            show(self.head_left, (self.x + self.body.get_width() * 0.2 + self.head_x, self.y - self.head_left.get_height() * 0.7  + self.head_y))
        else:
            show(self.head, (self.x + self.body.get_width() * 0.2 + self.head_x, self.y - self.head.get_height() * 0.7 + self.head_y)) 
        if self.player:
            self.frame += 1
        else:
            self.reset()
            
    def show_chain(self, factor):
        from Utils.Animation import show
        
        factor = factor / 100

        show(self.chain, (self.x + self.head_x * factor * 0.6 + self.body.get_width() / 2 - self.chain.get_width() / 2, self.y + self.head_y * factor))

    def reset(self):
        super().reset()
        self.momentum = self.og_momentum
        self.head_x_after = 0