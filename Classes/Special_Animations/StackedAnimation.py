from Classes.Animation import Animation

class StackedAnimation:
    def __init__(self, animations, play_idle_under=False):
        self.animations = animations
        self.player = False
        self.frame = 0
        self.x = 0
        self.y = 0
        self.play_idle_under = play_idle_under
        self.width = None
        for animation in animations:
            if isinstance(animation, Animation) and not animation.fullscreen:
                self.width = animation.width
                break

    def play(self):
        if self.frame == 0:
            for animation in self.animations:
                animation.player = True
        
        if self.play_idle_under:
            from Spiel import player
            player.selected_sword.idle_animation.play()

        for i in range(len(self.animations)):
            if self.animations[i].player:
                self.animations[i].play()
        self.player = any(animation.player for animation in self.animations)
        self.frame += 1
        if not self.player:
            self.reset()

    def reset(self):
        for animation in self.animations:
            animation.reset()
        self.player = False
        self.frame = 0
    
    def set_x_middle(self, x):
        for animation in self.animations:
            if isinstance(animation, Animation) and animation.fullscreen:
                continue
            animation.set_x_middle(x)