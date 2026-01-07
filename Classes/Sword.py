from Classes.Special_Animations.MultiPartAnimation import MultiPartAnimation
from Utils.Sounds import *
from Utils.Animation import *
from Classes.Magic_Types import *

class Sword:
    def __init__(self, atk, atr, name, 
                 magic_attacks, 
                 intro_animation, 
                 idle_animation, 
                 attack_animation, 
                 collect_magic_animation, 
                 thinking_animation, 
                 health_potion_animation, 
                 big_health_potion_animation, 
                 strength_potion_animation, 
                 magic_potion_animation, 
                 chaos_potion_animation,
                 super_strike_animation, 
                 super_strike_price,
                 second_magic_price, 
                 second_magic_name, 
                 second_magic_animations,
                 second_magic_play_hurt,
                 second_magic_play_last_frame,
                 second_magic_dont_play_idle,
                 third_magic_price, 
                 third_magic_name,
                 third_magic_animations,
                 third_magic_play_hurt,
                 third_magic_play_last_frame,
                 third_magic_dont_play_idle,
                 hurt_animation):
        
        def magic_factory(name, price):
            
            # Classes will be imported dynamically
            magic_classes = {
                "Paralyze": Paralyze, # type: ignore
                "Thunderstorm": ThunderStorm, # type: ignore
                "Burn" : Burn, # type: ignore
                "Inferno": Inferno, # type: ignore
                "Water Ring" : WaterRing, # type: ignore
                "Water Bed" : WaterBed, # type: ignore
                "Copy Cat" : CopyCat, # type: ignore
                "Hyper Concentration" : HyperConcentration, # type: ignore
                "Curse" : Curse, # type: ignore
                "Eternal Darkness" : EternalDarkness # type: ignore
            }

            if name in magic_classes:
                return magic_classes.get(name)(name, price)
            else:
                return None
        
        self.atk = atk
        self.atr = atr
        self.name = name 
        self.magic_attacks = magic_attacks
        self.super_strike_price = super_strike_price
        self.second_magic = magic_factory(second_magic_name, second_magic_price)
        self.third_magic = magic_factory(third_magic_name, third_magic_price)
        self.intro_animation = intro_animation
        self.idle_animation = idle_animation
        self.attack_animation = MultiPartAnimation([attack_animation, sword_slash_animation], play_hurt = True, is_enemy = False, play_last_frame = True)
        self.collect_magic_animation = collect_magic_animation
        self.thinking_animation = thinking_animation
        self.health_potion_animation = health_potion_animation
        self.big_health_potion_animation = big_health_potion_animation
        self.strength_potion_animation = strength_potion_animation
        self.magic_potion_animation = magic_potion_animation
        self.chaos_potion_animation = chaos_potion_animation
        self.super_strike_animation = super_strike_animation
        self.second_magic_animation = MultiPartAnimation(second_magic_animations, play_hurt = second_magic_play_hurt, is_enemy = False, play_last_frame = second_magic_play_last_frame, dont_play_idle = second_magic_dont_play_idle)
        self.third_magic_animation = MultiPartAnimation(third_magic_animations, play_hurt = third_magic_play_hurt, is_enemy = False, play_last_frame = third_magic_play_last_frame, dont_play_idle = third_magic_dont_play_idle)
        self.hurt_animation = hurt_animation