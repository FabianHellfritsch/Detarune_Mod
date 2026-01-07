from Classes.Animation import Animation

class WalkAnimation(Animation):
    def __init__(self, animation = None, width = 1920, height = 1080, loops = None, delay = None, sounds = None, sound_frames = None, x_offset_factor = 0, y_offset_factor = 0, player = False, is_enemy = True, play_idle = False, loop_infinite = False, fullscreen = False, x = None, y = None, special_flags = 0, walk_destination = 0):
        super().__init__(animation, width, height, loops, delay, None, None, x_offset_factor, y_offset_factor, player, is_enemy, play_idle, loop_infinite, fullscreen, x, y, special_flags)
        self.walk_destination = walk_destination
        self.sounds = sounds
        self.sound_frames = sound_frames
        self.sound_index = 0

    def play(self): 
        self.x += (self.walk_destination - self.og_x) / self.total_frames
        if self.sounds and self.delay == self.og_delay and self.sprite_index in self.sound_frames and not (self.sprite_index == 0 and self.loops == self.og_loops):
            if self.sound_index >= len(self.sounds):
                self.sound_index = 0
            self.sounds[self.sound_index].play()
            self.sound_index += 1
        super().play()

    def reset_coordinates(self):
        self.x = self.og_x
        self.y = self.og_y