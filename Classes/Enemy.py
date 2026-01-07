import pygame
import os
from natsort import natsorted
import random
import math
from Classes.Animation import Animation

class Enemy:
    def __init__(self, name, hp, atk, defs, atr, idle_animation, attack_animation, hurt_animation, death_animation, sleep_animation, attack_frame = 3):
        self.hp = hp
        self.max_hp = hp 
        self.atk = atk
        self.dead = False
        self.stuned = False
        self.thunder_storm = 0
        self.eternal_darkness = 0
        self.paralyzed = 0
        self.burnt = 0
        self.asleep = 0
        self.cursed = 0
        self.defs = defs
        self.name = name
        self.atr = atr
        self.attack_frame = attack_frame
        self.idle_animation = idle_animation
        self.attack_animation = attack_animation
        self.hurt_animation = hurt_animation
        self.death_animation = death_animation
        self.sleep_animation = sleep_animation

    def calc_damage(self):
            from Spiel import player

            if player.copy_cat:
                return round(self.atk * (random.randint(9,11) / 10) / (player.copy_defs if not player.switched_stats else player.copy_atk / 15), 0)
            else:
                return round(self.atk *  (random.randint(9,11) / 10) / (player.defs if not player.switched_stats else player.atk / 15), 0)
            
    def attack(self, damage):
        from Spiel import add_pop_up_number, player, check_enemy_hp

        crit = False             
        if not random.randint(0, 8) and not self.paralyzed:
            damage = damage * 1.4    
            crit = True   
        
        if self.eternal_darkness:
            damage *= 0.66
            
        damage = math.floor(damage) if damage > 1 else 1
        if damage < player.hp:
            player.hp -= damage 
        else:
            player.hp = 0

        if self.cursed > 0:
            curse_damage = math.floor(round(damage * 0.5, 0)) if round(damage * 0.5, 0) > 1 else 1
            if self.hp > curse_damage:
                self.hp -= curse_damage
            else:
                curse_damage = self.hp
                self.hp = 0
            check_enemy_hp()
            add_pop_up_number(curse_damage, "red", enemy_side=True)

        add_pop_up_number(damage, "white", crit)

    def reset_stats(self):
        self.hp = self.max_hp
        self.paralyzed = 0
        self.idle_animation.delay = 0
        self.idle_animation.og_delay = 0
        self.thunder_storm = 0
        self.burnt = 0
        self.asleep = 0
        self.cursed = 0
        self.eternal_darkness = 0
        self.stuned = 0
        self.idle_animation.reset()    
        self.death_animation.reset()
        self.hurt_animation.reset()
        self.attack_animation.reset()
        self.sleep_animation.reset()