from Classes.Special_Animations.WalkAnimation import WalkAnimation

class MultiPartAnimation():
    def __init__(self, animations, player = False, play_hurt = False, play_last_frame = False, is_enemy = False, dont_play_idle = False, play_later_animations_under = False):
        self.player = player
        self.play_hurt = play_hurt
        self.play_last_frame = play_last_frame
        self.animations = animations
        self.frame = 0
        self.is_enemy = is_enemy
        self.dont_play_idle = dont_play_idle
        self.play_later_animations_under = play_later_animations_under
        self.current_animation_index = 0
        self.is_after_walk_animation = False
        self.is_directly_after_walk_animation = False

    def play(self):
        if self.current_animation_index == 0:
            if self.frame == 0:
                self.animations[0].player = True
            self.animations[0].play()
        elif self.play_later_animations_under:
            self.animations[self.current_animation_index].play()
            self.play_extras_for_later_animation()                    
        else:
            self.play_extras_for_later_animation()
            self.animations[self.current_animation_index].play()

        if not self.animations[self.current_animation_index].player:
            self.current_animation_index += 1
            if self.current_animation_index < len(self.animations):
                self.animations[self.current_animation_index].player = True
                if type(self.animations[self.current_animation_index - 1]) is WalkAnimation:
                    self.is_after_walk_animation = True
                    self.is_directly_after_walk_animation = True
                if self.is_after_walk_animation and self.animations[self.current_animation_index - 1].width is not None:
                    animation = self.animations[self.current_animation_index - 1]
                    x_middle = animation.x + animation.width / 2
                    self.animations[self.current_animation_index].set_x_middle(x_middle)
                    if self.is_directly_after_walk_animation:
                        animation.reset_coordinates()
                        self.is_directly_after_walk_animation = False
            else:
                self.player = False

        self.frame += 1 # Increment undependent of the other animations delay or loops for better timing control within the magic casts
        if not self.player:
            self.reset()

    def reset(self):
        for animation in self.animations:
            animation.reset()
        self.current_animation_index = 0
        self.frame = 0
        self.player = False
        self.is_after_walk_animation = False

    def play_extras_for_later_animation(self):
        from Spiel import player, enemy

        if self.play_hurt:
            if self.is_enemy:
                player.selected_sword.hurt_animation.player = True
            else:
                enemy.hurt_animation.player = True

        if self.play_last_frame:
            self.animations[0].play(True)
        else:
            if not self.dont_play_idle:
                if self.is_enemy:
                    enemy.idle_animation.play()
                else:
                    player.selected_sword.idle_animation.play()

    def set_player_true(self):
        self.player = True
        self.animations[0].player = True

    def set_x_middle(self, x_middle):
        for animation in self.animations:
            animation.set_x_middle(x_middle)