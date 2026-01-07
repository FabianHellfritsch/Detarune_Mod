from Classes.Enemy import Enemy

class SpamtonNeo(Enemy):
    def __init__(self, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, hyper_beam_charge_animation, hyperbeam_fire_animation, rest_animation, attack_frame):
        super().__init__("Spamton NEO", hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, attack_frame)
        self.hyper_beam_charge_animation = hyper_beam_charge_animation
        self.hyper_beam_fire_animation = hyperbeam_fire_animation
        self.rest_animation = rest_animation
        self.super_armor_hp = 0 
        self.resting = 0
        self.hyper_beam_cooldown = 0
        self.charging = 0
        self.is_immune_to_status_effects = False
        self.in_second_phase = False
        self.banned_magic = []
        self.type_change_cooldown = 7
        self.marked_hyper_beam_info_as_important = False

    def ban_magic(self, magic):
        from Utils.Text import add_text_info

        add_text_info(f"{self.name} banned {magic}")
        self.banned_magic.append(magic)

    def start_charge(self):
        from Utils.Text import add_text_info

        add_text_info(f"{self.name} is starting to charge Hyper Beam!", not self.marked_hyper_beam_info_as_important)
        add_text_info(f"{self.name} is hyped! He can't be put to sleep or be paralyzed!")
        add_text_info("Attack him before he fires!")
        self.hyper_beam_charge_animation.player = True
        self.charging = 3
        self.super_armor_hp = 25
        self.marked_hyper_beam_info_as_important = True

    def charge(self):
        from Utils.Text import add_text_info

        self.charging -= 1
        if self.charging:
            add_text_info(f"{self.name} is charging...")
            
    def cancel_charge(self):
        from Utils.Text import add_text_info

        self.stuned = True
        self.hyper_beam_cooldown = 3
        self.charging = 0
        self.hyper_beam_charge_animation.reset()
        if self.eternal_darkness:
            self.atk *= 0.6
            self.defs *= 0.6
            add_text_info(f"{self.name} trembles in fear.")
            add_text_info(f"{self.name}'s attack dropped drastically.")
            add_text_info(f"{self.name}'s defense dropped drastically.")

    def start_hyper_beam(self):
        self.hyper_beam_fire_animation.player = True
        self.hyper_beam_charge_animation.reset()

    def hyper_beam_tick(self):
        self.attack(self.calc_damage() / 6)

    def start_rest(self):
        from Utils.Text import add_text_info
        
        self.resting = 3
        self.hyper_beam_cooldown = 7
        self.super_armor_hp = 0
        self.rest_animation.player = True
        add_text_info(f"{self.name} is resting")

    def rest(self):
        from Utils.Popupnumber import add_pop_up_number
        from Utils.Sounds import heal_sound
        from Spiel import enemy

        heal_amount = 20 if 20 < self.max_hp - self.hp else self.max_hp - self.hp
        enemy.hp += heal_amount
        add_pop_up_number(heal_amount, "green", enemy_side=True)
        heal_sound.play()
        self.resting -= 1
        if not self.resting:
            self.rest_animation.reset()
        
    def enter_second_phase(self):
        from Utils.Text import add_text_info
        from Classes.Attribute import Attribute

        self.atr = Attribute.DARK
        add_text_info(f"{self.name}'s type changed to dark", True)
        self.atk *= 1.15
        self.defs *= 1.15
        add_text_info(f"{self.name}'s stats increased")
        self.is_immune_to_status_effects = True
        add_text_info(f"{self.name} is now immune to status effects")
        self.burnt = 0
        self.paralyzed = 0
        self.cursed = 0
        self.in_second_phase = True

    def change_type(self):
        from Classes.Attribute import Attribute
        from Utils.Text import add_text_info
        import random

        possible_types = [Attribute.FIRE, Attribute.WATER, Attribute.ELECTRIC]
        if self.atr in possible_types: possible_types.remove(self.atr)
        new_type = random.choice(possible_types)
        self.atr = new_type
        new_type_s = "fire" if self.atr == Attribute.FIRE else (
            "water" if self.atr == Attribute.WATER else "electric"
        )
        add_text_info(f"{self.name}'s type changed to {new_type_s}", True)
        self.type_change_cooldown = 7

    def reset_stats(self):
        from Classes.Attribute import Attribute
        
        self.super_armor_hp = 0
        self.resting = 0
        self.hyper_beam_cooldown = 0
        self.charging = 0
        self.atr = Attribute.WATER
        super().reset_stats()