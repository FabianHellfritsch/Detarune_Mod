import pygame
import os
from natsort import natsorted
import random
from Classes.Enemy import Enemy
from Classes.Special_Animations.MultiPartAnimation import MultiPartAnimation

class Jevil(Enemy):
    def __init__(self, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, laugh_animation, attack_frame):
        from Utils.Animation import chaos_energy_animation

        super().__init__("Jevil", hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, attack_frame)
        self.chaos_stats = False
        self.chaos_attack = None
        self.chaos_defs = None
        self.chaos_cooldown = 0
        self.chaos = 0
        self.chaos_animation = MultiPartAnimation([laugh_animation, chaos_energy_animation], play_last_frame = True, is_enemy = True, play_later_animations_under = True)
        
    def calc_damage(self):
        from Spiel import player

        if self.chaos_stats:
            return round(self.chaos_attack * (random.randint(80,120) / 100) / player.defs, 0) if not player.switched_stats else round(self.chaos_attack * (random.randint(80,120) / 100) / (player.atk / 15), 0)
        elif self.chaos_stats and player.chaos_stats:
            return round (self.chaos_attack * (random.randint(80,120) / 100) / player.chaos_defs, 0) if not player.switched_stats else round (self.chaos_attack * (random.randint(80,120) / 100) / (player.chaos_atk / 15), 0)
        elif player.chaos_stats:
            return round(self.atk * (random.randint(80,120) / 100) / player.chaos_defs, 0) if not player.switched_stats else round(self.atk * (random.randint(80,120) / 100) / (player.chaos_atk / 15), 0)
        else:
            return super().calc_damage()
        
    def switch_stats(self):
        from Spiel import player

        defs = player.defs
        player.defs = round(player.atk / 15,1)
        player.atk = round(defs * 15,0)
        copy_defs = player.copy_defs
        player.copy_defs = round(player.copy_atk / 15,1) 
        player.copy_atk = round(copy_defs * 15,0)

    def cast_chaos(self):
        from Spiel import player

        def get_chaos_index():
            rand = random.random() + 1 # Get number between 1 and 2
            sign = random.randint(0, 1)
            if sign:
                sign = 1
            else:
                sign = -1
            return sign * rand / 10
        
        rand = random.randint(0, 4)
        self.chaos = random.randint(4,5)
        if rand == 0:
            player.switched_stats = True
            self.chaos_animation.animations[1].fill("yellow")
            return f"{self.name} switched {player.name}'s atk and defs stats\n"
        elif rand == 1:
            player.chaos_inventory = True
            self.chaos_animation.animations[1].fill("orange")
            return f"{self.name} brought chaos upon {player.name}'s inventory\n"
        elif rand == 2:
            self.chaos_animation.animations[1].fill("red")
            player.can_use_inventory = False
            return f"{self.name} locked {player.name}'s inventory\n"
        elif rand == 3:
            self.chaos_animation.animations[1].fill("purple")
            player.can_use_magic = False
            return f"{self.name} locked {player.name}'s magic\n"
        elif rand == 4: 
            self.chaos_animation.animations[1].fill("blue")
            rand = random.randint(1, 3)
            if rand == 1:
                player.set_chaosstats(get_chaos_index(), get_chaos_index())
                self.set_chaosstats(get_chaos_index(), get_chaos_index())
                return f"{self.name} brought chaos upon everyones stats\n"
            elif rand == 2:
                player.set_chaosstats(get_chaos_index(), get_chaos_index())
                return f"{self.name} brought chaos upon {player.name}'s stats\n"
            elif rand == 3:
                self.set_chaosstats(get_chaos_index(), get_chaos_index())
                return f"{self.name} brought chaos upon his stats\n"
                
    def set_chaosstats(self, atk_chaos_index, defs_chaos_index):
        self.chaos_stats = True
        self.chaos_defs = round(self.defs * (1 + defs_chaos_index),1)
        self.chaos_attack = round(self.atk * (1 + atk_chaos_index),0)

    def end_chaos(self): 
        from Spiel import player

        player.chaos_inventory = False
        player.can_use_inventory = True
        player.can_use_magic = True
        player.chaos_stats = False
        self.chaos_stats = False
        self.chaos_cooldown = 3
        player.switched_stats = False

    def reset_stats(self):
        from Utils.Animation import jevil_idle_animation
        
        super().reset_stats()
        self.chaos = 0
        self.end_chaos()
        self.chaos_cooldown = 0
        self.idle_animation = jevil_idle_animation