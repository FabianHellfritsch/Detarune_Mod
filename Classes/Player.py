import random
from Utils.Text import *
from Utils.Sounds import *
from Utils.Popupnumber import *
from Utils.Animation import *
from Classes.Attribute import Attribute
import math

# Magic prices
super_strike_price = 15

# Dual Shock
paralyze_price = 5
thunderstorm_price = 30

# Flaming Hellfire
burn_price = 5
inferno_price = 30

# Aqua Marine
water_ring_price = 20
water_bed_price = 30

# Critical Crusher
stealth_strike_price = 15
copy_cat_price = 10
hyper_concentration_price = 20

# Dark Claymore 
darkened_strike_price = 20
curse_price = 10
eternal_darkness_price = 100


class Player:
    def __init__(self, name, hp, atk, defs):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.atk = atk
        self.defs = defs
        self.copy_atk = None
        self.copy_defs = None
        self.chaos_atk = None
        self.chaos_defs = None
        self.chaos_inventory = 0
        self.chaos_stats = 0
        self.chaos = 0
        self.switched_stats = 0
        self.can_use_inventory = True
        self.can_use_magic = True
        self.atk_buff = 0
        self.dead = False
        self.inventory = {"Health Potion": 0, "Big Health Potion": 0, "Strength Potion": 0, "Magic Potion": 0}
        self.og_inventory = self.inventory.copy()
        self.sword_inventory = {"Rusty Sword": True, "Dual Shock": False, "Flaming Hellfire": False, "Aqua Marine": False, "Critical Crusher": False, "Dark Claymore": False}
        self.sword_mapping = {}
        self.gold = 0
        self.armor = 0
        self.mp = 0
        self.og_mp = self.mp
        self.hyper_concentration = 0
        self.copy_cat = 0
        self.water_ring = 0
        self.selected_sword = get_sword("Rusty Sword")
        self.enemy_counter = 0
        self.boss_counter = 0
        self.stuned = 0
        self.banned_magic = []
        self.shop_selection = 0
        self.has_black_shard = False

    def get_owned_swords(self):
        return [sword for sword in self.sword_inventory.keys() if self.sword_inventory[sword]]

    def update_sword_mapping(self):
        i = 0
        for sword in self.get_owned_swords():
            i += 1
            self.sword_mapping.update({str(i):sword})

    def equip_sword(self, id):
        if id in self.sword_mapping.keys():
            if self.sword_mapping[id] == self.selected_sword.name:
                add_text_info(f"{self.name} already has the {self.selected_sword.name} equipped")
                select_sound.play()
            else:
                self.selected_sword.intro_animation.reset()
                self.selected_sword = get_sword(f"{self.sword_mapping[id]}")
                add_text_info(f"{self.name} equipped the {self.selected_sword.name}")
                equip_sound.play()
                self.selected_sword.intro_animation.player = True

    def item_selection(self, item):
        is_item_unlocked = True
        if item == "Big Health Potion" and self.boss_counter < 1:
            is_item_unlocked = False
        elif item == "Magic Potion" and self.boss_counter < 2:
            is_item_unlocked = False

        if is_item_unlocked:
            if(self.inventory[item] > 0):
                self.inventory[item] -= 1
                return True
            else:  
                add_text_info(f"{self.name} doesn't have any {item}s left.")
                return False
        else:
            add_text_info("this item is locked.")
            return False
    
    def is_banned(magic):
            return None
    
    def health_potion_effect(self, heal_amount):
        if self.hp >= self.max_hp - heal_amount:  
            heal_amount = self.max_hp - self.hp                     
            self.hp = self.max_hp
        else: 
            self.hp += heal_amount

        add_buffered_pop_up_number(heal_amount, "green")
        return heal_amount

    def strength_potion_effect(self):
        self.atk_buff = 4

    def magic_potion_effect(self):
        mp_amount = 30
        if self.mp >= 70:
            mp_amount = 100 - self.mp
            self.mp = 100
        else:
            self.mp += 30

        add_buffered_pop_up_number(mp_amount, "purple")
        return mp_amount
        
    #fight section
    def check_mana(self,amount):
        if self.mp < amount:
            add_text_info(f"{self.name} doesn't have enough mana")
            return 0
        else:
            self.mp -= amount
            return 1
        
    def calc_damage(self, true_damage=False):
            from Spiel import enemy
            from Classes.Bosses.Jevil import Jevil
            from Classes.Bosses.King import King

            
            player_used_atk = None
            if self.switched_stats:
                if self.chaos_stats:
                    player_used_atk = self.chaos_defs
                elif self.copy_cat:
                    player_used_atk = self.copy_defs
                else:
                    player_used_atk = self.defs
                player_used_atk *= 15
            else:
                if self.chaos_stats:
                    player_used_atk = self.chaos_atk
                elif self.copy_cat:
                    player_used_atk = self.copy_atk
                else:
                    player_used_atk = self.atk
            
            enemy_used_defs = None
            if type(enemy) is Jevil and enemy.chaos_stats:
                enemy_used_defs = enemy.chaos_defs
            else:
                enemy_used_defs = enemy.defs
            if type(enemy) is King and enemy.is_enraged:
                enemy_used_defs *= 0.8

            damage = round(((player_used_atk + self.selected_sword.atk) * ((random.randint(9,11) if not true_damage else 11) / 10)) / enemy_used_defs, 0)
    
            return damage if damage > 0 else 1
  
    # attacks section  
    def attack(self, damage, crit=False, show_pop_up_number=True, is_eternal_darkness=False):
        from Spiel import enemy
        from Classes.Bosses.SpamtonNeo import SpamtonNeo
 
        if crit or self.hyper_concentration or (not is_eternal_darkness and not random.randint(0,5 if self.selected_sword.atr != Attribute.CRIT_UP else 2)):
            damage = damage * 1.65
            show_crit = True
        else:
            show_crit = False

        effectiveness, color = self.calc_effectiveness(enemy)    
        if effectiveness == 0:
            damage = damage * 0.6              
        elif effectiveness == 1:
            damage = damage * 1.5

        if self.atk_buff and not is_eternal_darkness:
            damage *= 1.4       

        if self.has_black_shard:
            damage *= 1.35

        damage = math.floor(damage) if damage > 1 else 1
        if type(enemy) is SpamtonNeo and (enemy.charging or enemy.resting): 
            damage = math.floor(damage / (3 if not is_eternal_darkness else 2)) if damage > 1 else 1
            if enemy.charging:
                enemy.super_armor_hp = enemy.super_armor_hp - damage if damage < enemy.super_armor_hp else 0
        enemy.hp = enemy.hp - damage if damage < enemy.hp else 0

        if show_pop_up_number:
            add_pop_up_number(damage, color, show_crit, effectiveness, True)

    def calc_effectiveness(self,enemy):
        if (self.selected_sword.atr == Attribute.FIRE and enemy.atr == Attribute.WATER) or (self.selected_sword.atr == Attribute.WATER and enemy.atr == Attribute.ELECTRIC) or (self.selected_sword.atr == Attribute.ELECTRIC and enemy.atr == Attribute.FIRE) or (enemy.atr == Attribute.DARK and self.selected_sword.atr != Attribute.DARK and self.selected_sword.atr != Attribute.CRIT_UP and self.selected_sword.atr != Attribute.NORMAL):
            return 0, "lightblue"
        elif (self.selected_sword.atr == Attribute.FIRE and enemy.atr == Attribute.ELECTRIC) or (self.selected_sword.atr == Attribute.ELECTRIC and enemy.atr == Attribute.WATER) or (self.selected_sword.atr == Attribute.WATER and enemy.atr == Attribute.FIRE) or (self.selected_sword.atr == Attribute.DARK and enemy.atr == Attribute.DARK):
            return 1, "orange"
        else:
            return -1, "white"

    def set_chaosstats(self, atk_chaos_index, defs_chaos_index):
        self.chaos_stats = True
        if self.copy_cat:   
            self.chaos_atk = round(self.copy_atk * (1 + atk_chaos_index),0)
            self.chaos_defs = round(self.copy_defs * (1 + defs_chaos_index),1)
        else:
            self.chaos_atk = round(self.atk * (1 + atk_chaos_index),0)
            self.chaos_defs = round(self.defs * (1 + defs_chaos_index),1)

    # item section
    def use_chaos_potion(self):
        from Spiel import obfuscate_string, player
        
        # Determine the used item and the item effect
        used_item = None
        available_items = []

        # Get items which are available
        for item, stock in self.inventory.items():
            if stock > 0:
                available_items.append(item)
        if len(available_items) == 0:
            add_text_info(f"{player.name} doesn't have any potions left.")
            return
        
        used_item = random.choice(available_items)
        item_effect_rand = random.randint(0, 2)

        # use item and trigger effect
        if item_effect_rand == 0:
            heal_amount = self.health_potion_effect(random.randint(50, 100))
            if heal_amount < 30:
                item_effect_text = f"hE Al%hEd {heal_amount} xP, Be Si /cY eT {self.hp} hG"
            elif heal_amount < 50:
                item_effect_text = f"Oh eA:dHl {heal_amount} h3, $e cI N&e oW {self.hp} Üp"
            elif heal_amount < 75:
                item_effect_text = f"o6 He/aöd {heal_amount} P[, Ha ls ?oY aT {self.hp} L$"
            else:
                item_effect_text = f"7e Hl89Ed {heal_amount} hß, 7e u3 n0w @t {self.hp} h§"
        elif item_effect_rand == 1:
            self.strength_potion_effect()
            item_effect_text = f"7E n4W d+laz d8§bel dAnHge F$ß 3 r0&=d*"
        elif item_effect_rand == 2:
            mp_amount = self.magic_potion_effect()
            item_effect_text = f"H$ G@in%T {mp_amount} M& #Ud i? Jow tA {self.mp} (p"

        if used_item == "Health Potion":
            used_item_text = "U$3d @ H3@l%h ß0t!0n"
        elif used_item == "Strength Potion":
            used_item_text = "U$3d y S+R3n7(h pö1i0n"
        elif used_item == "Big Health Potion":
            used_item_text = "U$3d # Blg H€@l7h pØt!0n"
        elif used_item == "Magic Potion":
            used_item_text = "U$3d Ma9iK pOti0n"

        add_text_info(f"{obfuscate_string(self.name)} {used_item_text}, {item_effect_text}\n")
        self.inventory[used_item] -= 1  

    def reset_stats(self):
        self.mp = self.og_mp
        self.inventory = self.og_inventory.copy()
        self.dead = False
        self.hp = self.max_hp
        self.atk_buff = 0
        self.water_ring = 0
        self.hyper_concentration = 0
        self.copy_cat = 0
        self.selected_sword.intro_animation.reset()
        self.selected_sword.intro_animation.player = True
        self.selected_sword.attack_animation.reset()
        self.selected_sword.hurt_animation.reset()

    def get_armor_name(self):
        armor_names = {
            0: "None",
            1: "Chain Armor",
            2: "Iron Armor",
            3: "Diamond Armor"
        }
        return armor_names.get(self.armor, "Unknown Armor")

def get_sword(name):
    from Classes.Sword import Sword

    if name == "Rusty Sword":
        return Sword(0, Attribute.NORMAL, name, 
                     [f"1 = Super Strike {super_strike_price} mp"], 
                     kris_intro_rusty_sword_animation, 
                     kris_idle_rusty_sword_animation, 
                     kris_attack_rusty_sword_animation, 
                     kris_collect_magic_rusty_sword_animation, 
                     kris_thinking_rusty_sword_animation, 
                     kris_health_potion_rusty_sword_animation, 
                     kris_big_health_potion_rusty_sword_animation, 
                     kris_strength_potion_rusty_sword_animation, 
                     kris_magic_potion_rusty_sword_animation, 
                     kris_chaos_potion_rusty_sword_animation,
                     kris_super_strike_rusty_sword_animation, 
                     super_strike_price,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     None,
                     kris_hurt_rusty_sword_animation)
    elif name == "Dual Shock":
        return Sword(5, Attribute.ELECTRIC, name, 
                     [f"1 = Super Strike {super_strike_price} mp", f"2 = Paralyze {paralyze_price} mp", f"3 = Thunder Storm {thunderstorm_price} mp"], 
                     kris_intro_dual_shock_animation, 
                     kris_idle_dual_shock_animation, 
                     kris_attack_dual_shock_animation, 
                     kris_collect_magic_dual_shock_animation, 
                     kris_thinking_dual_shock_animation, 
                     kris_health_potion_dual_shock_animation, 
                     kris_big_health_potion_dual_shock_animation, 
                     kris_strength_potion_dual_shock_animation, 
                     kris_magic_potion_dual_shock_animation, 
                     kris_chaos_potion_dual_shock_animation,
                     kris_super_strike_dual_shock_animation, 
                     super_strike_price,
                     paralyze_price,
                     "Paralyze",
                     [kris_paralyze_dual_shock_animation, paralyze_lightning_appear_animation],
                     False,
                     False,
                     False,
                     thunderstorm_price,
                     "Thunderstorm",
                     [kris_thunderstorm_dual_shock_animation, thunderstorm_cloud_appear],
                     False,
                     False,
                     False,
                     kris_hurt_dual_shock_animation)
    elif name == "Flaming Hellfire":
        return Sword(5, Attribute.FIRE, name, 
                     [f"1 = Super Strike {super_strike_price} mp", f"2 = Burn {burn_price} mp", f"3 = Inferno {inferno_price} mp"], 
                     kris_intro_flaming_hellfire_animation, 
                     kris_idle_flaming_hellfire_animation, 
                     kris_attack_flaming_hellfire_animation, 
                     kris_collect_magic_flaming_hellfire_animation, 
                     kris_thinking_flaming_hellfire_animation, 
                     kris_health_potion_flaming_hellfire_animation, 
                     kris_big_health_potion_flaming_hellfire_animation, 
                     kris_strength_potion_flaming_hellfire_animation, 
                     kris_magic_potion_flaming_hellfire_animation, 
                     kris_chaos_potion_flaming_hellfire_animation,
                     kris_super_strike_flaming_hellfire_animation, 
                     super_strike_price,
                     burn_price,
                     "Burn",
                     [kris_burn_flaming_hellfire_animation, burn_flame_appear_animation],
                     False,
                     False,
                     False,
                     inferno_price,
                     "Inferno",
                     [kris_inferno_flaming_hellfire_animation, inferno_beam_animation],
                     True,
                     True,
                     False,
                     kris_hurt_flaming_hellfire_animation)
    elif name == "Aqua Marine":
        return Sword(5, Attribute.WATER, name, 
                     [f"1 = Super Strike {super_strike_price} mp", f"2 = Water Ring {water_ring_price} mp", f"3 = Water Bed {water_bed_price} mp"], 
                     kris_intro_aqua_marine_animation, 
                     kris_idle_aqua_marine_animation, 
                     kris_attack_aqua_marine_animation, 
                     kris_collect_magic_aqua_marine_animation, 
                     kris_thinking_aqua_marine_animation, 
                     kris_health_potion_aqua_marine_animation, 
                     kris_big_health_potion_aqua_marine_animation, 
                     kris_strength_potion_aqua_marine_animation, 
                     kris_magic_potion_aqua_marine_animation, 
                     kris_chaos_potion_aqua_marine_animation,
                     kris_super_strike_aqua_marine_animation, 
                     super_strike_price,
                     water_ring_price,
                     "Water Ring",
                     [kris_water_ring_aqua_marine_animation], 
                     False,
                     False,
                     False,
                     water_bed_price,
                     "Water Bed",
                     [kris_water_bed_aqua_marine_animation, kris_water_bed_aqua_marine_second_part_animation], 
                     False,
                     False,
                     True,
                     kris_hurt_aqua_marine_animation)
    elif name == "Critical Crusher":
        return Sword(10, Attribute.CRIT_UP, name, 
                     [f"1 = Stealth Strike {stealth_strike_price} mp", f"2 = Copy Cat {copy_cat_price} mp", f"3 = Hyper Concentration {hyper_concentration_price} mp"], 
                     kris_intro_critical_crusher_animation, 
                     kris_idle_critical_crusher_animation, 
                     kris_attack_critical_crusher_animation, 
                     kris_collect_magic_critical_crusher_animation, 
                     kris_thinking_critical_crusher_animation, 
                     kris_health_potion_critical_crusher_animation, 
                     kris_big_health_potion_critical_crusher_animation, 
                     kris_strength_potion_critical_crusher_animation, 
                     kris_magic_potion_critical_crusher_animation, 
                     kris_chaos_potion_critical_crusher_animation, 
                     kris_stealth_strike_critical_crusher_animation, 
                     stealth_strike_price,
                     copy_cat_price,
                     "Copy Cat",
                     [kris_copy_cat_critical_crusher_animation],
                     False,
                     False,
                     False,
                     hyper_concentration_price,
                     "Hyper Concentration",
                     [kris_hyper_concentration_critical_crusher_breath_animation],
                     False,
                     False,
                     False,
                     kris_hurt_critical_crusher_animation)
    elif name == "Dark Claymore":
        return Sword(15, Attribute.DARK, name, 
                     [f"1 = Darkened Strike {darkened_strike_price} mp", f"2 = Curse {curse_price} mp", f"3 = Eternal Darkness {eternal_darkness_price} mp"], 
                     kris_intro_dark_claymore_animation, 
                     kris_idle_dark_claymore_animation, 
                     kris_attack_dark_claymore_animation, 
                     kris_collect_magic_dark_claymore_animation, 
                     kris_thinking_dark_claymore_animation, 
                     kris_health_potion_dark_claymore_animation, 
                     kris_big_health_potion_dark_claymore_animation, 
                     kris_strength_potion_dark_claymore_animation, 
                     kris_magic_potion_dark_claymore_animation, 
                     kris_chaos_potion_dark_claymore_animation,
                     kris_darkened_strike_dark_claymore_animation, 
                     darkened_strike_price,
                     curse_price,
                     "Curse",
                     [kris_curse_dark_claymore_animation],
                     False,
                     False,
                     False,
                     eternal_darkness_price,
                     "Eternal Darkness",
                     [kris_walk_animation, kris_head_lower_animation, kris_ominous_laugh_animation, kris_creepy_laugh_animation, kris_knife_ground_attack_animation, kris_fountain_create_animation, chara_animation], 
                     False,
                     False,
                     True,
                     kris_hurt_dark_claymore_animation)