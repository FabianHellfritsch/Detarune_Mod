from Classes.Magic import Magic

class Curse(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import enemy, player
        from Utils.Text import add_text_info
        from Classes.Bosses.SpamtonNeo import SpamtonNeo

        if not is_first_animation and not animation_player:
            if type(enemy) is SpamtonNeo and enemy.is_immune_to_status_effects:
                add_text_info("But nothing happened", True)
            else:
                enemy.cursed = 5
                add_text_info(f"{enemy.name} was cursed! For 5 turns he will take half the damage he inflicts on {player.name}", True)