from Classes.Animation import Animation

class ShakingZoomAnimation(Animation):
    def __init__(
        self,
        animation=None,
        width=1920,
        height=1080,
        loops=None,
        delay=None,
        sound=None,
        sound_frame=None,
        x_offset_factor=0,
        y_offset_factor=0,
        player=False,
        is_enemy=True,
        play_idle=False,
        loop_infinite=False,
        fullscreen=False,
        x=None,
        y=None,
        special_flags=0,
        og_alpha=255,
        alpha_transition_frames=0,
        alpha_transition_delay=0,
        fade_in_frames=0,
        fade_out_frames=0,
        center=False,
        true_on_top=False,
        shake_intensity=0,
        zoom_scale=1
    ):
        super().__init__(
            animation=animation,
            width=width,
            height=height,
            loops=loops,
            delay=delay,
            sound=sound,
            sound_frame=sound_frame,
            x_offset_factor=x_offset_factor,
            y_offset_factor=y_offset_factor,
            player=player,
            is_enemy=is_enemy,
            play_idle=play_idle,
            loop_infinite=loop_infinite,
            fullscreen=fullscreen,
            x=x,
            y=y,
            special_flags=special_flags,
            og_alpha=og_alpha,
            alpha_transition_frames=alpha_transition_frames,
            alpha_transition_delay=alpha_transition_delay,
            fade_in_frames=fade_in_frames,
            fade_out_frames=fade_out_frames,
            center=center,
            true_on_top=true_on_top
        )
        self.shake_intensity = shake_intensity
        self.shake_index = 0
        self.zoom_scale = zoom_scale
        self.og_width = self.width
        self.og_height = self.height
        self.center_x = self.x
        self.center_y = self.y

    def play(self, play_last_frame = False, x_offset = 0, y_offset = 0):
        new_width = int(self.og_width * (1 + (self.zoom_scale - 1) * self.frame / self.total_frames))
        new_height = int(self.og_height * (1 + (self.zoom_scale - 1) * self.frame / self.total_frames))
        width_change = new_width - self.width 
        height_change = new_height - self.height
        self.width = new_width
        self.height = new_height
        self.center_x -= width_change / 2
        self.center_y -= height_change / 2

        if self.shake_index == 0:
            self.x = self.center_x + self.shake_intensity
            self.y = self.center_y + self.shake_intensity
        elif self.shake_index == 1:
            self.x = self.center_x - self.shake_intensity
            self.y = self.center_y + self.shake_intensity
        elif self.shake_index == 2:
            self.x = self.center_x + self.shake_intensity
            self.y = self.center_y - self.shake_intensity
        elif self.shake_index == 3:
            self.x = self.center_x - self.shake_intensity
            self.y = self.center_y - self.shake_intensity
        self.shake_index += 1
        
        if self.shake_index > 3:
            self.shake_index = 0
        super().play(play_last_frame, x_offset, y_offset)