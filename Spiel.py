import pygame
import random
import math
from Classes.Bosses.King import King
from Classes.Bosses.Jevil import Jevil
from Classes.Bosses.SpamtonNeo import SpamtonNeo
from Classes.Bosses.RoaringKnight import RoaringKnight
from Classes.Enemy import Enemy
from Classes.Player import Player
from Classes.Attribute import Attribute
from Utils.Text import *
from Utils.Sounds import *
from Utils.Animation import *
from Utils.Popupnumber import *


# MARK: Variable Init

# Pygame setup
pygame.init()
screen = pygame.display.set_mode(flags=pygame.FULLSCREEN)
clock = pygame.time.Clock()
running = True
volume = 0.8
pygame.mixer.init()
spamton_neo_loop_started = False
spamton_neo_loop_surpressed = False
pygame.mixer.music.set_volume(volume)

in_shop = False   
jevil_attack_frame = 2
spamton_neo_attack_frame = 4 
player_turn = True
battle_start = True
in_battle = True
input_blocked = True # Set to true at the start since the intro animation will instantly play
show_inventory_menu = False
show_sword_menu = False
show_magic_menu = False
show_shop_menu = False
show_shop_visit_choice = False
player = Player("Kris", 100, 15, 1)
question_text = None
seam_impatient_animation.sprite_index = 0
seam_talk_animation.sprite_index = 0
seam_laugh_animation.sprite_index = 0
seam_impatient_animation.player = False
seam_laugh_animation.player = False
seam_impatient_animation.delay = 0
seam_talk_animation.player = False
is_super_strike = False
buffered_pop_up_numbers = []
checked_status = False
game_over_input_done = False
game_over_heart_is_right = False
game_over_heart_is_left = False
is_player_turn_end_buffered = False
chaos_effect = None
paralyze_effective = False # Used to check if an enemy can attack while being paralyzed
on_top_sprites = []
true_on_top_sprites = []
magic_to_ban = None
game_beaten = False
is_roaring_knight_unlocked = False
text_info_lock_timer = 0
appeared_enemy_indexes = []

# MARK: Enemy Init    
def enemy_init(should_init_roaring_knight=False):
    global appeared_enemy_indexes

    if should_init_roaring_knight:
        return RoaringKnight("Roaring Knight", 150, 45, 7, Attribute.DARK, roaring_knight_idle_animation, roaring_knight_attack_animation, roaring_knight_hurt_animation, roaring_knight_death_animation, roaring_knight_sleep_animation, roaring_knight_roar_animation, attack_frame=2)
    if player.enemy_counter == 5:
        appeared_enemy_indexes.clear()
        if player.boss_counter == 0:           
            return King(200, 30, 1.5, Attribute.FIRE, king_idle_animation, king_attack_animation, king_hurt_animation, king_death_animation, king_sleep_animation)
        elif player.boss_counter == 1:
            return Jevil(350, 40, 2, Attribute.ELECTRIC, jevil_idle_animation, jevil_attack_animation, jevil_hurt_animation, jevil_death_animation, jevil_sleep_animation, jevil_laugh_animation, jevil_attack_frame)
        elif player.boss_counter == 2:
            return SpamtonNeo(450, 55, 2.5, Attribute.WATER, spamton_neo_idle_animation, spamton_neo_attack_animation, spamton_neo_hurt_animation, spamton_neo_death_animation, spamton_neo_sleep_animation, spamton_neo_hyper_beam_charge_animation, spamton_neo_hyper_beam_fire_animation, spamton_neo_rest_animation, spamton_neo_attack_frame)
    else:  
        # Make sure every enemy appears once before each boss
        rand = 0 if player.boss_counter == 0 and player.enemy_counter == 0 else random.randint(0, 4)
        while rand in appeared_enemy_indexes: rand = (rand + 1) % 5
        appeared_enemy_indexes.append(rand)
        if rand == 0:
            if player.boss_counter == 2:
                return Enemy("Checkers", 130, 38, 1.7, "normal", checkers_idle_animation, checkers_attack_animation, checkers_hurt_animation, checkers_death_animation, checkers_sleep_animation)
            elif player.boss_counter == 1:
                return Enemy("Checkers", 100, 30, 1.4, "normal", checkers_idle_animation, checkers_attack_animation, checkers_hurt_animation, checkers_death_animation, checkers_sleep_animation)
            else:
                return Enemy("Checkers", 50, 18, 1, "normal", checkers_idle_animation, checkers_attack_animation, checkers_hurt_animation, checkers_death_animation, checkers_sleep_animation)
        elif rand == 1:
            if player.boss_counter == 2:
                return Enemy("Werewire", 140, 37, 1.6, Attribute.ELECTRIC, werewire_idle_animation, werewire_attack_animation, werewire_hurt_animation, werewire_death_animation, werewire_sleep_animation, attack_frame=2)
            elif player.boss_counter == 1:
                return Enemy("Werewire", 110, 28, 1.2, Attribute.ELECTRIC, werewire_idle_animation, werewire_attack_animation, werewire_hurt_animation, werewire_death_animation, werewire_sleep_animation, attack_frame=2)
            else:
                return Enemy("Ponman", 70, 19, 0.85, Attribute.ELECTRIC, ponman_idle_animation, ponman_attack_animation, ponman_hurt_animation, ponman_death_animation, ponman_sleep_animation)
        elif rand == 2:
            if player.boss_counter == 2:
                return Enemy("Clover", 110, 44, 2, Attribute.FIRE, clover_idle_animation, clover_attack_animation, clover_hurt_animation, clover_death_animation, clover_sleep_animation)
            elif player.boss_counter == 1:
                return Enemy("Clover", 90, 30, 1.5, Attribute.FIRE, clover_idle_animation, clover_attack_animation, clover_hurt_animation, clover_death_animation, clover_sleep_animation)
            else:
                return Enemy("Rudinn Ranger", 40, 25, 1.2, Attribute.FIRE, rudinn_ranger_idle_animation, rudinn_ranger_attack_animation, rudinn_ranger_hurt_animation, rudinn_ranger_death_animation, rudinn_ranger_sleep_animation)
        elif rand == 3:
            if player.boss_counter == 2:
                return Enemy("Miss Mizzle", 150, 32, 1.5, Attribute.WATER, miss_mizzle_idle_animation, miss_mizzle_attack_animation, miss_mizzle_hurt_animation, miss_mizzle_death_animation, miss_mizzle_sleep_animation)
            elif player.boss_counter == 1:
                return Enemy("Miss Mizzle", 120, 26, 1.3, Attribute.WATER, miss_mizzle_idle_animation, miss_mizzle_attack_animation, miss_mizzle_hurt_animation, miss_mizzle_death_animation, miss_mizzle_sleep_animation)
            else:
                return Enemy("Mizzle", 60, 17, 1.2, Attribute.WATER, mizzle_idle_animation, mizzle_attack_animation, mizzle_hurt_animation, mizzle_death_animation, mizzle_sleep_animation)
        elif rand == 4:
            if player.boss_counter == 2:      
                return Enemy("Starwalker", 140, 31, 1.9, Attribute.DARK, starwalker_idle_animation, starwalker_attack_animation, starwalker_hurt_animation, starwalker_death_animation, starwalker_sleep_animation)
            elif player.boss_counter == 1:
                return Enemy("Starwalker", 100, 24, 1.6, Attribute.DARK, starwalker_idle_animation, starwalker_attack_animation, starwalker_hurt_animation, starwalker_death_animation, starwalker_sleep_animation)
            else:
                return Enemy("Checkers", 50, 18, 1, "normal", checkers_idle_animation, checkers_attack_animation, checkers_hurt_animation, checkers_death_animation, checkers_sleep_animation)
    return None
enemy = enemy_init()

# Battle methods
def setup_values_for_next_fight(should_trigger_roaring_knight_fight=False):
    global player_turn, show_shop_menu, in_shop, in_battle, enemy, battle_start, is_player_turn_end_buffered, input_blocked

    if player.mp <= 90:
        player.mp += 10
    else:
        player.mp = 100
    player.og_mp = player.mp
    player.og_inventory = player.inventory.copy()
    player.atk_buff = 0
    player.water_ring = 0
    player.hyper_concentration = 0
    player.copy_cat = 0
    player.chaos_inventory = 0
    player.chaos_stats = 0
    player.chaos = 0
    player.switched_stats = 0
    player.can_use_inventory = True
    player.can_use_magic = True
    player.hp = player.max_hp
    player.dead = False
    player_turn = True
    player.selected_sword.intro_animation.reset()
    player.selected_sword.intro_animation.player = True
    player.selected_sword.attack_animation.reset()
    player.selected_sword.hurt_animation.reset()
    enemy.burnt = 0
    enemy.thunder_storm = 0
    enemy.paralyzed = 0
    enemy.asleep = 0
    enemy.cursed = 0
    enemy.eternal_darkness = 0
    enemy.idle_animation.reset()    
    enemy.death_animation.reset()
    enemy.hurt_animation.reset()
    enemy.attack_animation.reset()
    enemy.sleep_animation.reset()
    if type(enemy) is Jevil:
            enemy.chaos = 0
            enemy.chaos_cooldown = 0
    set_text(["1 = Attack", "3 = Inventory"], ["2 = Magic", "4 = Collect Magic"])
    show_shop_menu = False
    in_shop = False
    in_battle = True
    battle_start = True
    is_player_turn_end_buffered = False
    input_blocked = True
    lightning_strike_animation.reset()
    burn_damage_animation.reset()
    asleep_animation.reset()
    burnt_animation.reset()
    thunder_storm_animation.reset()
    paralyzed_animation.reset()
    pygame.mixer.stop()
    enemy = enemy_init(should_trigger_roaring_knight_fight)
    if type(enemy) is King:
        add_text_info(f"{enemy.name} attacks you!", True)
    elif type(enemy) is Jevil:
        add_text_info(f"{enemy.name} appears to bring chaos!", True)
    elif type(enemy) is SpamtonNeo:
        add_text_info(f"{enemy.name} wants to BaTTLe YOU! now it's your CHANCE to be A BIG SHOT!!", True)
    elif type(enemy) is RoaringKnight:
        add_text_info(f"Secret boss {enemy.name} appears.", True)

def restart_battle():
    global battle_start, is_player_turn_end_buffered, game_over_heart_is_left, game_over_heart_is_right, game_over_input_done, in_battle, spamton_neo_loop_started, spamton_neo_loop_surpressed, input_blocked, player_turn

    player.reset_stats()
    enemy.reset_stats()
    player_turn = True
    input_blocked = False
    battle_start = True
    is_player_turn_end_buffered = False
    game_over_heart_is_left = False
    game_over_heart_is_right = False
    game_over_input_done = False
    in_battle = True
    spamton_neo_loop_started = False
    spamton_neo_loop_surpressed = False
    asleep_animation.reset()
    burnt_animation.reset()
    thunder_storm_animation.reset()
    paralyzed_animation.reset()

    for _ in enumerate(text_infos):    
        remove_text_info() 

def check_enemy_hp():
    from Utils.Animation import jevil_weakend_animation

    global player_turn

    if enemy.hp <= 0:
        enemy.dead = True
        enemy.death_animation.player = True
        player_turn = False
    elif type(enemy) is Jevil and enemy.hp / enemy.max_hp * 100 < 20:   
        enemy.idle_animation = jevil_weakend_animation 
        enemy.sleep_animation = jevil_weakend_animation
        if enemy.asleep:
            enemy.sleep_animation.animation = get_animation("Sprites/Enemies/Jevil/weakend+sleep")
    elif type(enemy) is SpamtonNeo and enemy.charging and enemy.super_armor_hp <= 0:
        enemy.cancel_charge()

def check_player_hp():
    global in_battle, spamton_neo_loop_surpressed

    if player.hp <= 0:
        player.dead = True
        game_over_animation.player = True
        pygame.mixer.music.stop()
        in_battle = False
        if type(enemy) is SpamtonNeo and not spamton_neo_loop_started:
            spamton_neo_loop_surpressed = True

# Shop section
def select_shop_item(price, buytext, item):
    seam_talk_animation.reset()
    seam_laugh_animation.reset()
    seam_impatient_animation.reset()
    
    if (item == "Big Health Potion" or item == "Critical Crusher") and player.boss_counter < 1:
        add_text_info("I can't sell you this item until you've defeated one boss")
        seam_talk_animation.player = True  
        return
    elif (item == "Magic Potion" or item == "Dark Claymore") and player.boss_counter < 2:
        add_text_info("I can't sell you this item until you've defeated two bosses")   
        seam_talk_animation.player = True  
        return
    elif item in player.sword_inventory:
        if player.sword_inventory[item]:
            add_text_info(f"you already bought this sword")
            seam_talk_animation.player = True
            return
        
    if player.gold >= price:
        player.gold -= price
        try:
            player.inventory[item] += 1
            add_text_info(buytext)
            seam_laugh_animation.player = True
        except:
            try:
                if player.sword_inventory[item] < 1:
                    seam_laugh_animation.player = True
                    player.sword_inventory[item] += 1
                    seam_laugh_animation.player = True
                    add_text_info(buytext)
                else:
                    add_text_info(f"you already bought this sword")
                    seam_talk_animation.player = True
            except:     
                if item == "atk up":
                    player.atk += 5
                elif item == "hp up":
                    player.max_hp += 50
                elif item == "Chain Armor":
                    player.defs += 0.2
                    player.armor += 1
                elif item == "Iron Armor":
                    player.defs += 0.4
                    player.armor += 1
                elif item == "Diamond Armor":
                    player.defs += 0.6
                    player.armor += 1
                add_text_info(buytext)
                seam_laugh_animation.player = True
        update_shop_text()
    else:
        seam_impatient_animation.player = True
        add_text_info("you don't have enough gold")

def buffer_player_turn_end():
    global is_player_turn_end_buffered
    is_player_turn_end_buffered = True

def end_player_turn():
    global paralyze_effective, player_turn, show_crit_symbol, chaos_effect, input_blocked, checked_status, magic_to_ban

    check_enemy_hp()
    show_crit_symbol = False
    if not enemy.dead:
        if magic_to_ban:
            enemy.banned_magic.append(magic_to_ban)
            add_text_info(f"{enemy.name} banned {magic_to_ban}", True)
            magic_to_ban = None
        if enemy.asleep:
            add_text_info(f"{enemy.name} is asleep and can't attack!")
            input_blocked = False
            checked_status = False
        else:
            if type(enemy) is SpamtonNeo and enemy.hp < enemy.max_hp * 0.6 and not enemy.in_second_phase:
                enemy.enter_second_phase()
            if type(enemy) is SpamtonNeo and not enemy.in_second_phase and not enemy.type_change_cooldown and random.random() < 0.25:
                enemy.change_type()
            if type(enemy) is King and enemy.hp < enemy.max_hp / 2 and not enemy.is_enraged:
                enemy.enrage()
            if not enemy.stuned:
                paralyze_effective = random.random() < 0.22 if enemy.paralyzed else False # 22% chance of the enemy not attacking when paralyzed
                if not paralyze_effective:
                    if type(enemy) is Jevil and not enemy.chaos and not enemy.chaos_cooldown and random.random() < 0.33:
                        chaos_effect = enemy.cast_chaos()  
                        enemy.chaos_animation.player = True
                        player_turn = False
                    elif type(enemy) is SpamtonNeo and not enemy.charging and enemy.hyper_beam_cooldown == 0 and enemy.resting == 0 and random.random() < 0.33:
                        enemy.start_charge()
                        input_blocked = False
                        checked_status = False
                    elif type(enemy) is SpamtonNeo and enemy.charging:
                        enemy.charge()
                        if enemy.charging:
                            input_blocked = False
                            checked_status = False
                        else:
                            enemy.start_hyper_beam()
                            player_turn = False
                    elif type(enemy) is SpamtonNeo and enemy.resting:
                        enemy.rest()
                        input_blocked = False
                        checked_status = False
                    elif type(enemy) is RoaringKnight and not enemy.roar_cooldown and random.random() < 0.25:
                        enemy.start_roar()
                        player_turn = False
                    elif type(enemy) is RoaringKnight and not enemy.heal_cooldown and enemy.hp < enemy.max_hp and random.random() < 0.30:
                        enemy.heal()
                        input_blocked = False
                        checked_status = False
                    else:
                        enemy.attack_animation.player = True
                        player_turn = False
                else:
                    add_text_info(f"{enemy.name} is paralyzed and can't attack!")
                    input_blocked = False
                    checked_status = False
            else:
                add_text_info(f"{enemy.name} is stuned and can't attack!")
                input_blocked = False
                checked_status = False
                enemy.stuned = False
         
def end_enemy_turn():
    global player_turn, input_blocked, checked_status

    player_turn = True
    input_blocked = False if not player.selected_sword.hurt_animation.player else True # If the hurt animation is playing the animation_playing variable will be set to False when it finishes
    checked_status = False
    if type(enemy) is Jevil and not enemy.asleep and random.random() < 0.4:
        random.choice(jevil_random_mid_battle_sounds).play()

def get_sleep_animation_x_offset():
    return enemy.sleep_x_offset_factor * enemy.sleep_animation.width + enemy.sleep_animation.x_offset_factor * enemy.sleep_animation.width

def get_sleep_animation_y_offset():
    return enemy.sleep_y_offset_factor * enemy.sleep_animation.height + enemy.sleep_animation.y_offset_factor * enemy.sleep_animation.height

def apply_damage(entity, amount, play_hurt=True, show_pop_up_number=True):
    if amount < entity.hp:
        entity.hp -= amount
    else:
        amount = entity.hp
        entity.hp = 0

    if play_hurt:
        if type(entity) is Player:
            entity.selected_sword.hurt_animation.player = True
        elif type(entity) is Enemy:
            entity.hurt_animation.player = True
    
    if type(entity) is SpamtonNeo and enemy.charging:
        if amount < entity.super_armor_hp:
            entity.super_armor_hp -= amount
        else:
            entity.super_armor_hp = 0

    if show_pop_up_number:
        add_pop_up_number(amount, "white", enemy_side=True)

# Game Loop
while running:
    events = pygame.event.get()
    if True in [event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) for event in events]:
        running = False
    else: 
        if True in [event.type == pygame.KEYDOWN for event in events]:
            # Remove current text_info if there are any                
            if count_text_infos() :
                if not text_info_lock_timer:
                    remove_text_info()
                events.clear()

        if text_info_lock_timer: text_info_lock_timer -= 1
        
        # MARK: Background Animation
        if in_shop:
            show(shop_background, (0, 0))
        elif in_battle:
            if type(enemy) is King:
                king_battle_background_animation.play()
            elif type(enemy) is Jevil:
                jevil_battle_background_animation.play()
            elif type(enemy) is SpamtonNeo:
                spamton_neo_battle_background_animation.play()
            elif type(enemy) is RoaringKnight:
                roaring_knight_background_animation.play()
            else:
                battle_background_animation.play()

        if in_battle:
            # MARK: Update Status 
            if not checked_status:
                # Player status 
                if player.atk_buff > 0:
                    player.atk_buff -= 1
                    if not player.atk_buff:   
                        add_text_info(f"{player.name}'s attack buff is over", True) 
                if player.water_ring > 0:
                    player.water_ring -= 1
                    recovered_hp = 0
                    if player.hp <= player.max_hp - 10:
                        recovered_hp = 10
                        player.hp += 10
                    else:
                        recovered_hp = player.max_hp - player.hp
                        player.hp = player.max_hp
                    add_pop_up_number(recovered_hp, "green")
                    heal_sound.play()
                    if not player.water_ring:
                        add_text_info(f"{player.name}'s water ring is gone", True)
                if player.hyper_concentration > 0:
                    player.hyper_concentration -= 1
                    if not player.hyper_concentration:
                        add_text_info(f"{player.name}'s hyper concentration is over", True)

                # Enemy status
                if enemy.paralyzed > 0:
                    enemy.paralyzed -= 1
                    if not enemy.paralyzed:
                        enemy.idle_animation.delay = 0
                        enemy.idle_animation.og_delay = 0
                        add_text_info(f"{enemy.name}'s paralysis is over", True)
                        paralyzed_animation.player = False
                if enemy.thunder_storm > 0:
                    damage = 30
                    if type(enemy) is SpamtonNeo and (enemy.charging or enemy.resting):
                        damage /= 3
                    if enemy.atr is Attribute.DARK:
                        damage /= 2
                    damage = math.floor(damage)
                    apply_damage(enemy, damage)
                    lightning_strike_animation.player = True
                if enemy.burnt > 0:
                    if type(enemy) is SpamtonNeo and (enemy.charging or enemy.resting):
                        damage /= 3
                    damage = 10
                    damage = math.floor(damage)
                    apply_damage(enemy, damage)
                    burn_damage_animation.player = True
                if enemy.asleep > 0:
                    enemy.asleep -= 1
                    if not enemy.asleep:
                        add_text_info(f"{enemy.name} woke up")
                        enemy.sleep_animation.reset()
                        if type(enemy) is Jevil and enemy.hp / enemy.max_hp * 100 < 20 and type(enemy.idle_animation) is JevilWeakendIdleAnimation:
                            enemy.idle_animation.animation = get_animation("Sprites/Enemies/Jevil/weakend")
                        asleep_animation.player = False
                if enemy.cursed > 0:
                    enemy.cursed -= 1
                    if not enemy.cursed:
                        add_text_info(f"{enemy.name} is not cursed anymore", True)
                if enemy.eternal_darkness > 0:
                    enemy.eternal_darkness -= 1
                    if not enemy.eternal_darkness:
                        add_text_info(f"{enemy.name} is freed from darkness", True)
                if type(enemy) is Jevil:
                    if enemy.chaos_cooldown > 0:
                        enemy.chaos_cooldown -= 1
                    if enemy.chaos > 0:
                        enemy.chaos -= 1
                        if not enemy.chaos:
                            add_text_info(f"{enemy.name}'s chaos is over for now...", True)
                            enemy.end_chaos()
                if type(enemy) is SpamtonNeo:
                    if enemy.hyper_beam_cooldown:
                        enemy.hyper_beam_cooldown -= 1
                    if enemy.type_change_cooldown:
                        enemy.type_change_cooldown -= 1
                if type(enemy) is RoaringKnight:
                    if enemy.roar_cooldown:
                        enemy.roar_cooldown -= 1
                    if enemy.heal_cooldown:
                        enemy.heal_cooldown -= 1
                checked_status = True

            if player_turn:
                # Handle battle events
                if not enemy.dead and not player.dead:
                    for event in events:
                        if event.type == pygame.KEYDOWN:
                            # MARK: Inventory Events
                            if show_inventory_menu:
                                if player.chaos_inventory and event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                                    if (event.key == pygame.K_2 and player.boss_counter < 1) or (event.key == pygame.K_4 and player.boss_counter < 2):
                                        add_text_info("this item is locked.")
                                    else:
                                        player.selected_sword.thinking_animation.player = False
                                        show_inventory_menu = False
                                        reset_text()
                                        player.selected_sword.chaos_potion_animation.player = True
                                        player.use_chaos_potion()
                                elif event.key == pygame.K_1:
                                    select_sound.play()
                                    if player.item_selection("Health Potion"):
                                        player.selected_sword.thinking_animation.player = False
                                        show_inventory_menu = False
                                        reset_text()
                                        player.selected_sword.health_potion_animation.player = True
                                        player.health_potion_effect(50)                            
                                elif event.key == pygame.K_2:
                                    select_sound.play()
                                    if player.item_selection("Big Health Potion"):
                                        player.selected_sword.thinking_animation.player = False
                                        show_inventory_menu = False
                                        reset_text()
                                        player.selected_sword.big_health_potion_animation.player = True
                                        player.health_potion_effect(100)                            
                                elif event.key == pygame.K_3:
                                    select_sound.play()
                                    if player.item_selection("Strength Potion"):
                                        player.selected_sword.thinking_animation.player = False
                                        show_inventory_menu = False  
                                        reset_text()
                                        player.selected_sword.strength_potion_animation.player = True
                                        player.strength_potion_effect()
                                elif event.key == pygame.K_4:
                                    select_sound.play()
                                    if player.item_selection("Magic Potion"):
                                        player.selected_sword.thinking_animation.player = False
                                        show_inventory_menu = False
                                        reset_text()
                                        player.selected_sword.magic_potion_animation.player = True
                                        player.magic_potion_effect()
                                elif event.key == pygame.K_5:
                                    update_sword_inventory_text()
                                    player.update_sword_mapping()
                                    select_sound.play()
                                    show_inventory_menu = False
                                    show_sword_menu = True
                                elif event.key == pygame.K_0:
                                    player.selected_sword.thinking_animation.player = False
                                    input_blocked = False
                                    exit_sound.play()
                                    show_inventory_menu = False
                                    reset_text()   

                            # MARK: Sword Inventory Events
                            elif show_sword_menu:
                                if event.key == pygame.K_1:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("1")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_2:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("2")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_3:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("3")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_4:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("4")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_5:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("5")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_6:
                                    player.selected_sword.thinking_animation.player = False
                                    player.equip_sword("6")
                                    update_sword_inventory_text()
                                    player.selected_sword.thinking_animation.player = True
                                elif event.key == pygame.K_0:
                                    show_inventory_menu = True  
                                    show_sword_menu = False
                                    exit_sound.play()
                                    update_inventory_text()

                            # MARK: Magic events
                            elif show_magic_menu:
                                if event.key == pygame.K_0:
                                    select_sound.play()
                                    player.selected_sword.thinking_animation.player = False
                                    input_blocked = False
                                    exit_sound.play()
                                    show_magic_menu = False
                                    reset_text()
                                elif event.key == pygame.K_1 and player.check_mana(player.selected_sword.super_strike_price):     
                                    select_sound.play()
                                    player.selected_sword.thinking_animation.player = False
                                    player.selected_sword.super_strike_animation.player = True
                                    show_magic_menu = False
                                    input_blocked = True
                                    reset_text()
                                elif event.key == pygame.K_2 and player.selected_sword.name != "Rusty Sword" and player.check_mana(player.selected_sword.second_magic.price):
                                    select_sound.play()
                                    if type(enemy) is SpamtonNeo and player.selected_sword.second_magic.name in enemy.banned_magic:
                                        add_text_info(f"{player.selected_sword.second_magic.name} is banned")
                                    else:
                                        player.selected_sword.second_magic_animation.set_player_true()
                                        player.selected_sword.thinking_animation.player = False
                                        show_magic_menu = False
                                        reset_text()
                                elif event.key == pygame.K_3 and player.selected_sword.name != "Rusty Sword" and (player.selected_sword.name != "Dark Claymore" or player.has_black_shard) and player.check_mana(player.selected_sword.third_magic.price):
                                    select_sound.play()
                                    if type(enemy) is SpamtonNeo and player.selected_sword.third_magic.name in enemy.banned_magic:
                                        add_text_info(f"{player.selected_sword.third_magic.name} is banned")
                                    else:
                                        player.selected_sword.third_magic_animation.set_player_true()
                                        player.selected_sword.thinking_animation.player = False
                                        show_magic_menu = False
                                        reset_text()                               
                            # MARK: Action events
                            elif not input_blocked and player_turn:
                                if event.key == pygame.K_1:
                                    select_sound.play()
                                    player.selected_sword.attack_animation.player = True
                                    input_blocked = True                                     
                                elif event.key == pygame.K_2:
                                    select_sound.play()
                                    if player.can_use_magic:
                                        player.selected_sword.thinking_animation.player = True
                                        input_blocked = True
                                        show_magic_menu = True
                                        update_magic_text()
                                    else:
                                        add_text_info(f"{player.name}'s magic is locked")             
                                elif event.key == pygame.K_3:
                                    select_sound.play()
                                    if player.can_use_inventory:
                                        player.selected_sword.thinking_animation.player = True
                                        input_blocked = True
                                        show_inventory_menu = True
                                        update_inventory_text()
                                    else:
                                        add_text_info(f"{player.name}'s inventory is locked")
                                elif event.key == pygame.K_4:
                                    select_sound.play()
                                    if player.mp < 100:
                                        if player.mp < 95:
                                            mp_amount = 5
                                        else:
                                            mp_amount = 100 - player.mp
                                        player.mp += mp_amount
                                        player.selected_sword.collect_magic_animation.player = True
                                        input_blocked = True
                                        enemy_side_pop_up_number = False
                                        add_buffered_pop_up_number(mp_amount, "purple")
                                    else:
                                        add_text_info(f"{player.name} is already at full mp")

            # MARK: Cast Magic
            if player.selected_sword.second_magic_animation.player:        
                player.selected_sword.second_magic.cast(player.selected_sword.second_magic_animation.animations[0].player, player.selected_sword.second_magic_animation.frame, player.selected_sword.second_magic_animation.player)
            elif player.selected_sword.third_magic_animation.player:            
                player.selected_sword.third_magic.cast(player.selected_sword.third_magic_animation.animations[0].player, player.selected_sword.third_magic_animation.frame, player.selected_sword.third_magic_animation.player)
                    
            if not enemy.dead:
                # MARK: Enemy Animations
                if player_turn:
                    if enemy.hurt_animation.player:
                        enemy.hurt_animation.play()
                        if is_player_turn_end_buffered and not enemy.hurt_animation.player:
                            end_player_turn()
                            is_player_turn_end_buffered = False
                    elif type(enemy) is SpamtonNeo and enemy.hyper_beam_charge_animation.player:
                        enemy.hyper_beam_charge_animation.play()
                    elif type(enemy) is SpamtonNeo and enemy.rest_animation.player:
                        enemy.rest_animation.play()
                    elif enemy.sleep_animation is not None and enemy.sleep_animation.player: 
                        enemy.sleep_animation.play()
                    else:
                        enemy.idle_animation.play()    
                else:
                    if enemy.attack_animation.player:
                        if enemy.attack_frame == enemy.attack_animation.frame and enemy.attack_animation.delay == enemy.attack_animation.og_delay:
                            player_hurt_sound.play()
                            player.selected_sword.hurt_animation.player = True
                            enemy.attack(enemy.calc_damage())
                            check_player_hp()
                        enemy.attack_animation.play()
                        if not enemy.attack_animation.player:
                            end_enemy_turn()
                    elif type(enemy) is Jevil and enemy.chaos_animation.player:
                        enemy.chaos_animation.play()
                        if not enemy.chaos_animation.player:
                            add_text_info(chaos_effect, True)
                            end_enemy_turn()
                    elif type(enemy) is SpamtonNeo and enemy.hyper_beam_fire_animation.player:
                        enemy.hyper_beam_fire_animation.play()
                        player_hurt_sound.play()
                        player.selected_sword.hurt_animation.player = True
                        enemy.hyper_beam_tick()
                        if not enemy.hyper_beam_fire_animation.player:
                            check_player_hp()
                            if not player.dead:
                                enemy.start_rest()
                                end_enemy_turn()
                    elif type(enemy) is RoaringKnight and enemy.roar_animation.player:
                        enemy.roar_animation.play()
                        if not enemy.roar_animation.player:
                            enemy.roar()
                            end_enemy_turn()
                
                # Enemy status effects
                # Paralyzed
                if paralyzed_animation.player:
                    paralyzed_animation.play()

                # Thunder Storm
                if thunder_storm_animation.player:
                    if lightning_strike_animation.player:
                        lightning_strike_animation.play()
                        if not lightning_strike_animation.player:
                            enemy.thunder_storm -= 1
                            check_enemy_hp()
                            if not enemy.dead and not enemy.thunder_storm:
                                add_text_info(f"The thunder storm is over", True)
                                thunder_storm_animation.player = False
                    thunder_storm_animation.play()

                # Burnt
                if burn_damage_animation.player:
                    burn_damage_animation.play()
                    if not burn_damage_animation.player:
                        enemy.burnt -= 1
                        check_enemy_hp()
                        if not enemy.dead and not enemy.burnt:
                            add_text_info(f"{enemy.name} is not burning anymore", True)
                            burnt_animation.player = False
                elif burnt_animation.player:
                    burnt_animation.play()
                
                # Asleep
                if asleep_animation.player:
                    asleep_animation.play(False, enemy.sleep_animation.sleep_status_x_offset - asleep_animation.width // 2, enemy.sleep_animation.sleep_status_y_offset)
                    
                # MARK: Player Animations      
                if player.selected_sword.intro_animation.player:
                    if player.selected_sword.intro_animation.frame == 0 and battle_start:
                        pygame.mixer.music.load("Sounds/battle_start.mp3")
                        pygame.mixer.music.play()
                        if type(enemy) is King:
                            pygame.mixer.music.queue("Music/king.ogg", loops=-1)
                        elif type(enemy) is Jevil:
                            pygame.mixer.music.queue("Music/joker.ogg", loops=-1)
                        elif type(enemy) is SpamtonNeo:
                            pygame.mixer.music.queue("Music/spamton_neo_beginning.mp3")
                        elif type(enemy) is RoaringKnight:
                            pygame.mixer.music.queue("Music/roaring_knight.mp3", loops=-1)
                        else:
                            pygame.mixer.music.queue("Music/battle.ogg", loops=-1)
                    player.selected_sword.intro_animation.play()
                    if not player.selected_sword.intro_animation.player and battle_start:
                        input_blocked = False
                        battle_start = False
                elif player.selected_sword.attack_animation.player:
                    if player.selected_sword.attack_animation.animations[1].player and player.selected_sword.attack_animation.animations[1].sprite_index == 0:
                        # If super_strike was used then increase the damage
                        if is_super_strike:
                            player.attack(player.calc_damage() * 1.8, True if player.selected_sword.name == "Critical Crusher" else False)
                            is_super_strike = False
                            if player.selected_sword.name == "Dark Claymore" and random.random() < 0.2 and (not type(enemy) is SpamtonNeo or not (enemy.charging or enemy.resting)):
                                enemy.stuned = True
                        else:
                            player.attack(player.calc_damage())
                    player.selected_sword.attack_animation.play()
                    handle_battle_animation_events(player.selected_sword.attack_animation.animations[1].sprite_index,
                                                player.selected_sword.attack_animation.animations[1].sound_frame,
                                                player.selected_sword.attack_animation.player)            
                elif player.selected_sword.collect_magic_animation.player:
                    player.selected_sword.collect_magic_animation.play() 
                    handle_battle_animation_events(player.selected_sword.collect_magic_animation.frame,
                                                    player.selected_sword.collect_magic_animation.sound_frame,
                                                    player.selected_sword.collect_magic_animation.player)  
                elif player.selected_sword.thinking_animation.player:   
                    player.selected_sword.thinking_animation.play()
                elif player.selected_sword.health_potion_animation.player:
                    player.selected_sword.health_potion_animation.play()  
                    handle_battle_animation_events(player.selected_sword.health_potion_animation.frame, 
                                                player.selected_sword.health_potion_animation.sound_frame, 
                                                player.selected_sword.health_potion_animation.player)        
                elif player.selected_sword.big_health_potion_animation.player:
                    player.selected_sword.big_health_potion_animation.play()    
                    handle_battle_animation_events(player.selected_sword.big_health_potion_animation.frame, 
                                                player.selected_sword.big_health_potion_animation.sound_frame, 
                                                player.selected_sword.big_health_potion_animation.player)  
                elif player.selected_sword.strength_potion_animation.player:
                    player.selected_sword.strength_potion_animation.play()
                    handle_battle_animation_events(player.selected_sword.strength_potion_animation.frame, 
                                                player.selected_sword.strength_potion_animation.sound_frame, 
                                                player.selected_sword.strength_potion_animation.player)
                    if not player.selected_sword.strength_potion_animation.player:
                        add_text_info(f"{player.name} now deals increased damge for 3 rounds")
                elif player.selected_sword.magic_potion_animation.player:
                    player.selected_sword.magic_potion_animation.play()
                    handle_battle_animation_events(player.selected_sword.magic_potion_animation.frame, 
                                                player.selected_sword.magic_potion_animation.sound_frame, 
                                                player.selected_sword.magic_potion_animation.player)   
                elif player.selected_sword.chaos_potion_animation.player:
                    player.selected_sword.chaos_potion_animation.play()
                    handle_battle_animation_events(player.selected_sword.chaos_potion_animation.frame,
                                                player.selected_sword.chaos_potion_animation.sound_frame, 
                                                player.selected_sword.chaos_potion_animation.player)    
                elif player.selected_sword.super_strike_animation.player:
                    player.selected_sword.super_strike_animation.play()
                    # After the super strike charge animation is done, play the attack animation
                    if not player.selected_sword.super_strike_animation.player:
                        player.selected_sword.attack_animation.player = True
                        is_super_strike = True
                elif player.selected_sword.second_magic_animation.player:
                    player.selected_sword.second_magic_animation.play()
                    player.selected_sword.second_magic.cast(player.selected_sword.second_magic_animation.animations[0].player, player.selected_sword.second_magic_animation.frame, player.selected_sword.second_magic_animation.player)
                    if not player.selected_sword.second_magic_animation.player:
                        if type(enemy) is SpamtonNeo and enemy.atr == Attribute.DARK:
                            magic_to_ban = player.selected_sword.second_magic.name
                        end_player_turn() if not enemy.hurt_animation.player else buffer_player_turn_end()
                elif player.selected_sword.third_magic_animation.player:
                    player.selected_sword.third_magic_animation.play()               
                    player.selected_sword.third_magic.cast(player.selected_sword.third_magic_animation.animations[0].player, player.selected_sword.third_magic_animation.frame, player.selected_sword.third_magic_animation.player)
                    if not player.selected_sword.third_magic_animation.player:
                        if type(enemy) is SpamtonNeo and enemy.atr == Attribute.DARK:
                            magic_to_ban = player.selected_sword.third_magic.name
                        end_player_turn() if not enemy.hurt_animation.player else buffer_player_turn_end()
                elif player.selected_sword.hurt_animation.player:
                    player.selected_sword.hurt_animation.play()
                    if not player.selected_sword.hurt_animation.player:
                        input_blocked = False
                else:
                    player.selected_sword.idle_animation.play()

                # Player status effects
                # Water Ring
                if player.water_ring:
                    water_ring_animation.play()

                # Spamton Neo music loop
                if type(enemy) is SpamtonNeo and not pygame.mixer.music.get_busy() and not spamton_neo_loop_started and not spamton_neo_loop_surpressed:
                    pygame.mixer.music.load("Music/spamton_neo.mp3")
                    pygame.mixer.music.play(loops=-1)
                    spamton_neo_loop_started = True
            
            # MARK: Enemy Death
            else:
                player.selected_sword.idle_animation.play()
                if enemy.death_animation.player:
                    enemy.death_animation.play()
                    if not enemy.death_animation.player:
                        input_blocked = False
                        if type(enemy) is SpamtonNeo:
                            add_text_info("Congratulations! You beat the game!", True)
                            game_beaten = True
                            game_beaten_sound.play()
                        else:
                            earned_gold = None
                            if type(enemy) in [King, Jevil]:
                                earned_gold = 30
                                player.boss_counter += 1
                                player.enemy_counter = 0
                            else:
                                if player.boss_counter == 0:
                                    earned_gold = 10
                                elif player.boss_counter == 1:
                                    earned_gold = 15
                                elif player.boss_counter == 2:
                                    earned_gold = 20
                                if type(enemy) is RoaringKnight:
                                    player.has_black_shard = True
                                    add_text_info(f"{player.name} got the Black Shard from {enemy.name}", True)
                                    add_text_info(f"{player.name}'s attack strongly increased")
                                    add_text_info(f"The Dark Claymore became stronger...")
                                    add_text_info(f"A new magic was added to the Dark Claymore...", True)
                                else:
                                    player.enemy_counter += 1
                            player.gold += earned_gold
                            add_text_info(f"{player.name} earned {earned_gold} gold")
                            question_text = custom_font.render(f"Should {player.name} visit the shop?", True, text_color)
                            set_text(["1 = yes"], ["2 = no"])
                            show_shop_visit_choice = True
                else:
                    if game_beaten:
                        if not count_text_infos(): running = False
                    else:
                        for event in events:
                            if event.type == pygame.KEYDOWN:
                                if event.key == pygame.K_1:
                                    show_shop_visit_choice = False
                                    in_shop = True
                                    in_battle = False
                                    show_shop_menu = True
                                    update_shop_text()
                                    pygame.mixer.stop()
                                    pygame.mixer.music.load("Music/shop.mp3")
                                    pygame.mixer.music.play(loops = -1)
                                elif event.key == pygame.K_2:
                                    show_shop_visit_choice = False
                                    setup_values_for_next_fight()

            # MARK: On Top Animations
            for sprite in on_top_sprites:
                sprite, xy, special_flags = sprite
                show(sprite, xy, special_flags)
            on_top_sprites.clear()

            # MARK: Update Progress Bars
            update_health_bar(player.hp, player.max_hp, x_sprites - 15, y_sprites + 270)
            update_health_bar(enemy.hp, enemy.max_hp, x_sprites + 1310, y_sprites + 270)
            update_mana_bar(player.mp, x_sprites - 140, y_sprites - 110)

            # MARK: True On Top Animations
            for sprite in true_on_top_sprites:
                sprite, xy, special_flags = sprite
                show(sprite, xy, special_flags)
            true_on_top_sprites.clear()

        # MARK: Shop
        elif in_shop:
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        select_shop_item(20, f"{player.name}'s atk increased from {player.atk} to {player.atk + 5}", "atk up")
                        break
                    elif event.key == pygame.K_2:
                        select_shop_item(20, f"{player.name}'s hp increased from {player.max_hp} to {player.max_hp + 50}", "hp up")
                        break
                    elif event.key == pygame.K_3:
                        select_shop_item(15, f"{player.name} bought the Dual Shock", "Dual Shock")
                        break
                    elif event.key == pygame.K_4:
                        select_shop_item(15, f"{player.name} bought the Flaming Hellfire", "Flaming Hellfire")
                        break
                    elif event.key == pygame.K_5:
                        select_shop_item(15, f"{player.name} bought the Aqua Marine", "Aqua Marine")
                        break
                    elif event.key == pygame.K_6:
                        select_shop_item(25, f"{player.name} bought the Critical Crusher", "Critical Crusher")
                        break
                    elif event.key == pygame.K_7:
                        did_not_own_sword = not player.sword_inventory["Dark Claymore"]
                        select_shop_item(50, f"{player.name} bought the Dark Claymore", "Dark Claymore")
                        bought_the_sword = player.sword_inventory["Dark Claymore"]
                        if did_not_own_sword and bought_the_sword:
                            add_text_info("There is an ominous energy eminating from it...", True)
                            add_text_info("It's guiding you somewhere...")
                            add_text_info("You should prepare...")
                            add_text_info(f"{5 - player.enemy_counter} left...")
                            is_roaring_knight_unlocked = True
                            update_shop_text()
                        break
                    elif event.key == pygame.K_8:
                        if player.armor == 0:
                            select_shop_item(5,f"{player.name} bought Chain Armor", "Chain Armor")
                        elif player.armor == 1:
                            select_shop_item(25, f"{player.name} bought Iron Armor", "Iron Armor")
                        elif player.armor == 2:
                            select_shop_item(45, f"{player.name} bought Diamond Armor", "Diamond Armor")
                        else:
                            add_text_info(f"I can't sell you better armor")
                            seam_talk_animation.player = True
                            seam_laugh_animation.player = False
                            seam_impatient_animation.player = False
                        break
                    elif event.key == pygame.K_a:
                        select_shop_item(3, f"{player.name} bought a health potion", "Health Potion")
                        break
                    elif event.key == pygame.K_s:
                        select_shop_item(7, f"{player.name} bought a big health potion", "Big Health Potion")
                        break
                    elif event.key == pygame.K_d:
                        select_shop_item(8, f"{player.name} bought a strength potion", "Strength Potion")
                        break
                    elif event.key == pygame.K_f:
                        select_shop_item(10, f"{player.name} bought a magic poiton", "Magic Potion")
                        break
                    elif event.key == pygame.K_r and is_roaring_knight_unlocked and not player.has_black_shard:
                        setup_values_for_next_fight(True)
                    elif event.key == pygame.K_0:
                        seam_talk_animation.reset()
                        seam_laugh_animation.reset()
                        seam_impatient_animation.reset()
                        setup_values_for_next_fight()
                        break

            # MARK: Seam Animations
            if seam_talk_animation.player:
                seam_talk_animation.play()
            elif seam_laugh_animation.player:
                seam_laugh_animation.play()
            elif seam_impatient_animation.player:
                seam_impatient_animation.play()
            else:
                seam_idle_animation.play()

        # MARK: Game Over      
        elif player.dead:
            if game_over_animation.player:           
                game_over_animation.play()
                if not game_over_animation.player:
                    pygame.mixer.music.load("Music/game_over.mp3")
                    pygame.mixer.music.play(loops = -1)
                    input_blocked = False
            else:          
                if not input_blocked:
                    # Game over navigation
                    for event in events:
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_LEFT:
                                if not game_over_input_done:
                                    game_over_middle_to_left_animation.player = True
                                    game_over_input_done = True
                                elif game_over_heart_is_right:
                                    game_over_right_to_left_animation.player = True
                            elif event.key == pygame.K_RIGHT:
                                if not game_over_input_done:
                                    game_over_middle_to_right_animation.player = True
                                    game_over_input_done = True
                                elif game_over_heart_is_left:
                                    game_over_left_to_right_animation.player = True
                            elif (event.key == pygame.K_RETURN or event.key == pygame.K_SPACE) and (game_over_heart_is_left or game_over_heart_is_right):
                                pygame.mixer.music.stop()
                                if game_over_heart_is_left:
                                    game_over_select_left_animation.player = True
                                elif game_over_heart_is_right:
                                    game_over_select_right_animation.player = True
                # Game over animations
                if not game_over_input_done:
                    game_over_animation.play(True)
                else:
                    if game_over_middle_to_left_animation.player:
                        game_over_middle_to_left_animation.play()
                        handle_game_over_animation_events(True, game_over_middle_to_left_animation.player)
                    elif game_over_middle_to_right_animation.player:
                        game_over_middle_to_right_animation.play()
                        handle_game_over_animation_events(False, game_over_middle_to_right_animation.player)
                    elif game_over_right_to_left_animation.player:
                        game_over_right_to_left_animation.play()
                        handle_game_over_animation_events(True, game_over_right_to_left_animation.player)
                    elif game_over_left_to_right_animation.player:
                        game_over_left_to_right_animation.play()
                        handle_game_over_animation_events(False, game_over_left_to_right_animation.player)
                    elif game_over_select_left_animation.player:
                        game_over_select_left_animation.play()
                        if not game_over_select_left_animation.player:
                            restart_battle()
                    elif game_over_select_right_animation.player:
                        game_over_select_right_animation.play()
                        if not game_over_select_right_animation.player:
                            running = False
                    elif game_over_heart_is_left:
                        game_over_middle_to_left_animation.play(True)
                    elif game_over_heart_is_right:
                        game_over_middle_to_right_animation.play(True)

        # Display pop up numbers        
        if len(pop_up_numbers) > 0:
            display_pop_up_numbers()

        # Display text
        if not player.dead:
            if in_shop:
                show_current_text(75, -750, -150, 250)
            else:
                show_current_text()
    clock.tick(9)
    pygame.display.update()
pygame.quit()