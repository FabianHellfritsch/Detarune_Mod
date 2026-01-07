from Classes.Magic import Magic

class WaterBed(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import enemy
        from Utils.Animation import get_animation, asleep_animation
        from Utils.Text import add_text_info
        from Classes.Bosses.Jevil import Jevil
        from Classes.Bosses.SpamtonNeo import SpamtonNeo

        if not animation_player:
            if type(enemy) is SpamtonNeo and (enemy.charging or enemy.resting or enemy.is_immune_to_status_effects):
                add_text_info("But nothing happened", True)
            else:
                enemy.asleep = 4
                enemy.sleep_animation.player = True
                asleep_animation.player = True

                if type(enemy) is Jevil and enemy.hp / enemy.max_hp * 100 < 20:
                    enemy.idle_animation = get_animation("Sprites/Enemies/Jevil/weakend")