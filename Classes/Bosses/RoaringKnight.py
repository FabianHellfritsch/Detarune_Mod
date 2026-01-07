from Classes.Enemy import Enemy
from Utils.Text import add_text_info
from Utils.Popupnumber import add_pop_up_number
from Utils.Sounds import heal_sound

class RoaringKnight(Enemy):
    def __init__(self, name, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, roar_animation, attack_frame=3):
        super().__init__(name, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, attack_frame)
        self.roar_animation = roar_animation
        self.atk_buff = 0
        self.roar_cooldown = 0
        self.heal_cooldown = 2
        self.marked_roar_info_as_important = False

    def start_roar(self):
        self.roar_animation.player = True
        self.idle_animation.reset()

    def roar(self):
        self.atk_buff += 1
        add_text_info(f"{self.name}'s attack increased", not self.marked_roar_info_as_important)
        self.roar_cooldown = 5
        self.marked_roar_info_as_important = True
    
    def heal(self):
        recovered_hp = 30 if self.hp < self.max_hp - 30 else self.max_hp - self.hp
        self.hp += recovered_hp
        add_pop_up_number(recovered_hp, "green", enemy_side=True)
        heal_sound.play()
        self.heal_cooldown = 8

    def attack(self, damage):
        damage += damage * self.atk_buff * 0.15
        super().attack(damage)

    def reset_stats(self):
        self.atk_buff = 0
        self.roar_cooldown = 0
        self.heal_cooldown = 2
        super().reset_stats()
