from Classes.Magic import Magic

class HyperConcentration(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import player
        from Utils.Text import add_text_info

        if not is_first_animation and not animation_player:
            player.hyper_concentration = 5
            add_text_info(f"{player.name} will only hit critical hits for the next 4 turns!", True)