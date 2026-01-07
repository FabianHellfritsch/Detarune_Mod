from Classes.Magic import Magic

class WaterRing(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import player

        if not is_first_animation and not animation_player:
            player.water_ring = 6