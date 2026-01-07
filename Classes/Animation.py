import pygame
import random

class Animation:
    def __init__(self, animation=None, width=1920, height=1080, loops=None, delay=None, sound=None, sound_frame=None, x_offset_factor=0, y_offset_factor=0, player=False, is_enemy=True, play_idle=False, loop_infinite=False, fullscreen=False, x=None, y=None, special_flags=0, og_alpha=255, alpha_transition_frames=0, alpha_transition_delay=0, fade_in_frames=0, fade_out_frames=0, center=False, beam=False, reference_animation=None, on_top=False, true_on_top=False, **kwargs):
        from Utils.Animation import enemy_hp_bar_center_x, player_hp_bar_center_x, hp_bar_top
    
        self.sprite_index = 0
        self.frame = 0
        self.animation = animation
        self.player = player
        self.loops = loops
        self.width = width 
        self.height = height
        self.og_loops = loops
        self.delay = delay
        self.og_delay = delay
        if sound is None:
            self.sound = sound
        elif isinstance(sound, list):
            self.sound = sound
        else:
            self.sound = [sound]
        self.sound_frame = sound_frame
        self.x_offset_factor = x_offset_factor
        self.y_offset_factor = y_offset_factor
        self.loop_infinite = loop_infinite
        self.play_idle = play_idle
        self.special_flags = special_flags
        self.og_alpha = og_alpha
        self.alpha_transition_frames = alpha_transition_frames
        self.alpha_transition_delay = alpha_transition_delay
        self.alpha = animation[0].get_alpha() if isinstance(animation, list) and len(animation) > 0 else og_alpha
        self.fade_in_frames = fade_in_frames
        self.fade_out_frames = fade_out_frames
        if self.animation and self.loops is not None and self.delay is not None:
            self.total_frames = len(self.animation) * self.loops * (self.delay + 1)
        elif self.animation and self.loops is not None:
            self.total_frames = len(self.animation) * self.loops
        elif self.animation and self.delay is not None:
            self.total_frames = len(self.animation) * (self.delay + 1)
        elif self.animation and isinstance(self.animation, list):
            self.total_frames = len(self.animation)
        else:   
            self.total_frames = 0
        self.fullscreen = fullscreen
        self.on_top = on_top
        self.true_on_top = true_on_top
        if x is None and y is None:
            if animation:
                if center:
                    self.x = 1920 / 2 - width / 2 + width * x_offset_factor
                    self.y = 1080 / 2 - height / 2 + height * y_offset_factor
                elif beam and reference_animation:
                    self.x = reference_animation.x - width + width * x_offset_factor
                    self.y = 1080 / 2 - height / 2 + height * y_offset_factor
                elif fullscreen:
                    self.x = 0
                    self.y = 0
                else:
                    if is_enemy:
                        self.x = enemy_hp_bar_center_x - width / 2 + width * x_offset_factor  
                    else:
                        self.x = player_hp_bar_center_x - width / 2 + width * x_offset_factor  
                    
                    self.y = hp_bar_top - height - 20 + height * y_offset_factor
        else:
            self.x = x
            self.y = y
        self.og_x = self.x
        self.og_y = self.y
            
    def play(self, play_last_frame = False, x_offset = 0, y_offset = 0):
        from Spiel import player
        from Utils.Animation import show
        import pygame

        if not play_last_frame:
            if self.fade_in_frames > self.frame:
                self.animation[self.sprite_index].set_alpha(int((self.alpha / self.fade_in_frames) * self.frame))
            elif self.fade_in_frames == self.frame and not (self.frame > self.alpha_transition_delay and self.frame < self.alpha_transition_delay + self.alpha_transition_frames) and not (self.frame == self.alpha_transition_delay + self.alpha_transition_frames):
                for i in range(len(self.animation)):
                    self.animation[self.sprite_index].set_alpha(self.alpha)

            if self.og_alpha != self.alpha and (self.alpha_transition_frames > 0 or self.alpha_transition_delay > 0): 
                if self.frame == self.fade_in_frames and self.frame < self.alpha_transition_delay:
                    for i in range(len(self.animation) if self.alpha_transition_delay >= len(self.animation) else self.alpha_transition_delay):
                        self.animation[i].set_alpha(self.og_alpha)
                elif self.frame == self.alpha_transition_delay + self.alpha_transition_frames:
                    for i in range(len(self.animation)) if self.loops > 1 else range(self.sprite_index, len(self.animation)):
                        self.animation[i].set_alpha(self.alpha)
            
            if self.frame > self.alpha_transition_delay and self.frame < self.alpha_transition_delay + self.alpha_transition_frames:
                self.animation[self.sprite_index].set_alpha(int(self.og_alpha + (self.alpha - self.og_alpha) * (self.frame - self.alpha_transition_delay) / self.alpha_transition_frames))

            if self.frame >= self.total_frames - self.fade_out_frames and self.fade_out_frames > 0:
                self.animation[self.sprite_index].set_alpha(int(self.alpha - (self.alpha / self.fade_out_frames) * (self.frame - (self.total_frames - self.fade_out_frames))))
            
            scaled_sprite = pygame.transform.scale(self.animation[self.sprite_index], (self.width, self.height))
            if self.sound and self.sound_frame == self.frame:
                random.choice(self.sound).play()
            
            if self.loops != -1:
                if self.delay is not None:           
                    if self.delay:
                        self.delay -= 1
                    else:
                        self.sprite_index += 1
                        self.delay = self.og_delay
                else:
                    self.sprite_index += 1

            if self.sprite_index >= len(self.animation):
                if self.loops:
                    self.loops -= 1
                if not self.loop_infinite and (self.loops is None or self.loops <= 0):
                    self.sprite_index = 0
                    self.frame = 0
                    self.delay = self.og_delay
                    self.loops = self.og_loops
                    self.player = False
                    if self.sound and self.sound_frame is None:
                        random.choice(self.sound).play()
                self.sprite_index = 0
            
            if self.player:
                self.frame += 1
        else:
            scaled_sprite = pygame.transform.scale(self.animation[-1], (self.width, self.height))

        if self.play_idle:
            player.selected_sword.idle_animation.play()

        if self.on_top:
            from Spiel import on_top_sprites
            on_top_sprites.append((scaled_sprite, (self.x + x_offset, self.y + y_offset), self.special_flags))
        elif self.true_on_top:
            from Spiel import true_on_top_sprites
            true_on_top_sprites.append((scaled_sprite, (self.x + x_offset, self.y + y_offset), self.special_flags))
        else:
            show(scaled_sprite, (self.x + x_offset, self.y + y_offset), self.special_flags)

    def reset(self):
        self.sprite_index = 0
        self.frame = 0
        self.delay = self.og_delay
        self.loops = self.og_loops
        self.player = False

    def fill(self, color):
        import pygame.surfarray
        import numpy as np
        import matplotlib.colors as mcolors

        rgb_color = np.array(tuple(int(x * 255) for x in mcolors.to_rgb(color)))
        is_lighter = False
        for surface in self.animation:
            pixel_array = pygame.surfarray.pixels3d(surface)
            alpha_array = pygame.surfarray.pixels_alpha(surface)
            mask = alpha_array > 0

            if is_lighter:
                lighter_color = np.clip(rgb_color + 90, 0, 255)  
                pixel_array[mask] = lighter_color
            else:
                pixel_array[mask] = rgb_color
            is_lighter = not is_lighter
            
            del pixel_array
            del alpha_array

    def set_x_middle(self, x_middle):
        self.x = x_middle - self.width / 2 + self.x_offset_factor * self.width