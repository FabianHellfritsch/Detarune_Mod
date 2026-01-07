from Classes.Animation import Animation

class SleepAnimation(Animation):
    def __init__(self, animation, width, height, sleep_status_x_offset_factor=0, sleep_status_y_offset_factor=0, x_offset_factor=0, y_offset_factor=0, delay=2, special_flags=0):
        super().__init__(animation, width, height, delay=delay, x_offset_factor=x_offset_factor, y_offset_factor=y_offset_factor, special_flags=special_flags, loop_infinite=True)
        
        # Render the sleep status animation based on the enemy and his width. The Zzz... 
        self.sleep_status_x_offset = int(width * sleep_status_x_offset_factor + width * x_offset_factor)
        self.sleep_status_y_offset = int(height * sleep_status_y_offset_factor + height * y_offset_factor)