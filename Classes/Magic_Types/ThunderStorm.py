from Classes.Magic import Magic

class ThunderStorm(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import enemy
        from Utils.Animation import thunder_storm_animation

        if not is_first_animation and not animation_player:
            enemy.thunder_storm = 3
            thunder_storm_animation.player = True