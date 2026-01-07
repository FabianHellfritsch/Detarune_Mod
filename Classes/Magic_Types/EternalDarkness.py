from Classes.Magic import Magic

class EternalDarkness(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)

    def cast(self, is_first_animation, frame, animation_player):
        from Spiel import player, enemy, volume
        from Utils.Text import add_text_info
        import Spiel
        import pygame

        if frame == 0:
            Spiel.spamton_neo_loop_surpressed = True

        # Slowly fade out, don't use fade cause it cuts the music
        if frame <= 10:
            pygame.mixer.music.set_volume(volume * (1 - frame / 10))
            if frame == 10:
                pygame.mixer.music.pause()         

        if not animation_player:
            player.attack(player.calc_damage(True) * 11, is_eternal_darkness=True)
            enemy.eternal_darkness = 5
            enemy.stuned = True
            if enemy.hp > 0:
                add_text_info(f"{enemy.name} was enveloped by darkness! Enemy attacks became weaker", True)
            Spiel.spamton_neo_loop_surpressed = False
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.unpause()
               