from Classes.Magic import Magic

class Inferno(Magic):
    def __init__(self, name, price):
        super().__init__(name, price)
        self.inferno_tick = 0

    def cast(self, is_first_animation, frame, animation_player):
        if not is_first_animation:
            self.inferno_tick_attack()
            self.inferno_tick += 1

        if not animation_player and not is_first_animation:
            self.inferno_tick = 0

    def inferno_tick_attack(self):
        from Spiel import player, transfer_pop_up_numbers

        player.attack(player.calc_damage() * self.inferno_tick * 0.0055)
        transfer_pop_up_numbers()