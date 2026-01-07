import pygame
from Classes.Animation import Animation

class DefaultEnemyAttackAnimation(Animation):
    def __init__(self, image, width, height):
        super().__init__(not None, width, height)
        self.image = pygame.transform.scale(image, (width, height))

    def play(self):
        from Spiel import player
        from Utils.Animation import show

        if self.frame >= 3:
            player.selected_sword.hurt_animation.player = True

            show(self.image, (self.x, self.y))
            if self.frame == 4 or player.dead:    
                self.player = False
                self.frame = 0            
        else:
            if self.frame == 2:   
                show(self.image, (self.x, self.y))
            elif self.frame == 1:
                show(self.image, (self.x - 200, self.y))
            elif self.frame == 0:
                show(self.image, (self.x - 100, self.y))

        if self.player:
            self.frame += 1