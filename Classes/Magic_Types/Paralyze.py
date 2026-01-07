from Classes.Magic import Magic

class Paralyze(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import enemy
        from Utils.Animation import paralyzed_animation
        from Utils.Text import add_text_info
        from Classes.Bosses.SpamtonNeo import SpamtonNeo

        if not is_first_animation and not animation_player:
            if type(enemy) is SpamtonNeo and (enemy.charging or enemy.resting or enemy.is_immune_to_status_effects ):
                add_text_info("But nothing happened", True)
            else:
                enemy.paralyzed = 5
                enemy.idle_animation.delay = 1
                enemy.idle_animation.og_delay = 1
                paralyzed_animation.player = True