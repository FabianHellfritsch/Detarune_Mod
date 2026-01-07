from Classes.Magic import Magic

class CopyCat(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import player
        from Spiel import enemy
        from Utils.Text import add_text_info

        if not is_first_animation and not animation_player:
            player.copy_cat = 5
            add_text_info(f"{player.name} copied {enemy.name}'s stats", True)
            player.copy_atk = enemy.atk
            player.copy_defs = enemy.defs