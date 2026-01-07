from Classes.Enemy import Enemy

class King(Enemy):
    def __init__(self, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation):
        super().__init__("King", hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation)
        self.is_enraged = False

    def enrage(self):
        from Utils.Text import add_text_info

        self.is_enraged = True
        add_text_info(f"{self.name} is enraged!", True)
        add_text_info(f"{self.name}'s attack increased dramatically")
        add_text_info(f"{self.name}'s defense dropped")

    def attack(self, damage):
        if self.is_enraged:
            damage *= 1.7
        super().attack(damage)

    def reset_stats(self):
        super().reset_stats()
        self.is_enraged = False