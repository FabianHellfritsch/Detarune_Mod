import pygame
import os
from natsort import natsorted
from Classes.Animation import Animation
from Classes.Special_Animations.JevilHurtAnimation import JevilHurtAnimation
from Classes.Special_Animations.DefaultEnemyAttackAnimation import DefaultEnemyAttackAnimation 
from Classes.Special_Animations.JevilWeakendIdleAnimation import JevilWeakendIdleAnimation
from Classes.Special_Animations.SleepAnimation import SleepAnimation
from Classes.Special_Animations.LevitationAnimation import LevitationAnimation 
from Classes.Special_Animations.WalkAnimation import WalkAnimation
from Classes.Special_Animations.MultiPartAnimation import MultiPartAnimation
from Classes.Special_Animations.StackedAnimation import StackedAnimation
from Classes.Special_Animations.ShakingZoomAnimation import ShakingZoomAnimation
from Classes.Special_Animations.AfterimageAnimation import AfterimageLevitationAnimation
from Classes.Special_Animations.AfterimageAnimation import AfterimageAnimation
from Classes.Special_Animations.AfterimageAnimation import AfterimageSleepAnimation
from Utils.Sounds import *
from Utils.Text import custom_font, mana_font
import copy

# !SCALE
__window_scale__ = 1 # Change this to scale the window

# MARK: Methods
def update_health_bar(hp, max_hp, x, y):
    show_rect("darkred", x, y, 200,20)
    percentage = hp / max_hp * 100
    if percentage > 50:
        show_rect("green", x, y, hp / max_hp * 200,20)
    elif percentage > 33:
        show_rect("yellow", x, y, hp / max_hp * 200,20)
    elif percentage > 15:
        show_rect("orange", x, y, hp / max_hp * 200,20)
    else:
        show_rect("red", x, y, hp / max_hp * 200,20)
    # By explicitly casting the hp to a int before casting it to a string it prevents the displayed number to be a float number, its stupid
    hp_stats = str(f"{str(int(hp))}/ {max_hp}")
    hp_stats_text = custom_font.render(hp_stats, True, "white")
    show(hp_stats_text, (x + 115 - len(hp_stats) * 12, y + 25))

def update_mana_bar(mp, x, y):
    show_rect("black", x-10, y-10, 60, 420)
    show_rect((255, 142, 67), x, y, 40, 400)
    show_rect("darkred", x, y, 40, 400 - mp * 4)
    show_rect("white" , x, y + 400 - mp * 4, 40, 3)

    # By explicitly casting the hp to a int before casting it to a string it prevents the displayed number to be a float number, its stupid
    player_hp = f"{str(int(mp))}MP"
    player_hp_text = mana_font.render(str(player_hp), True, "white")
    show(player_hp_text, (x - 35 , y - 80))

def get_animation(folder_path, alpha = 255):
    animation = []
    for file_name in natsorted(os.listdir(folder_path)):
        if file_name.endswith(".png"):
            sprite_path = os.path.join(folder_path, file_name)
            sprite = pygame.image.load(sprite_path)
            sprite.set_alpha(alpha)
            animation.append(sprite)
    return animation

def handle_battle_animation_events(current_frame, sound_frame, play_animation):
    from Spiel import end_player_turn, buffer_player_turn_end, enemy
    from Utils.Popupnumber import transfer_pop_up_numbers

    if not play_animation:
        end_player_turn() if not enemy.hurt_animation.player else buffer_player_turn_end()
   
    if current_frame == sound_frame:
        transfer_pop_up_numbers()

def handle_game_over_animation_events(heart_ends_left, animation_not_finished):
    from Spiel import game_over_heart_is_left, game_over_heart_is_right
    import Spiel

    if game_over_heart_is_left:
        Spiel.game_over_heart_is_left = False
    elif game_over_heart_is_right:
        Spiel.game_over_heart_is_right = False

    if not animation_not_finished:
        if heart_ends_left:
            Spiel.game_over_heart_is_left = True
        else:
            Spiel.game_over_heart_is_right = True

def show_rect(color, x, y, width, height): 
    if height < 0:
        height = 0
    if width < 0:
        width = 0
    surface = pygame.Surface((width, height))
    surface.fill(color)

    show(surface, (x, y))

def show(image, xy, special_flags = 0):
    from Spiel import screen

    x, y = xy
    x *= __window_scale__
    y *= __window_scale__
    scaled_image = pygame.transform.scale(image, (image.get_width() * __window_scale__, image.get_height() * __window_scale__))

    screen.blit(scaled_image, (x, y), special_flags=special_flags)

# MARK: Animation variables

# General
x_sprites = 200
y_sprites = 420
player_hp_bar_center_x = x_sprites + 85
enemy_hp_bar_center_x = x_sprites + 1410
hp_bar_top = y_sprites + 270

# MARK: Battlefield section
sword_slash_width = 150
sword_slash_height = 150
burn_flame_width = 350
burn_flame_height = 350
burn_flame_delay = 1
burn_flame_x_offset_factor = 0
burn_flame_y_offset_factor = 0.4
inferno_beam_width = 480
inferno_beam_height = 480
inferno_beam_loops = 4
water_ring_width = 320
water_ring_height = 320
water_ring_alpha = 110
water_ring_x_offset_factor = 0.03
water_ring_y_offset_factor = 0.09
asleep_width = 150
asleep_height = 150
asleep_delay = 2
chaos_energy_width = 300
chaos_energy_height = 300
chaos_energy_y_offset_factor = 0.25
chaos_energy_x_offset_factor = 0.05
chaos_energy_special_flag = pygame.BLEND_RGBA_ADD
lightning_bolt_width = 43
lightning_bolt_base_height = 20
lightnining_bolt_scale_factor = 5
paralyzed_x_offset_factor = 0.05
paralyzed_y_offset_factor = -0.6
thunder_storm_cloud_base_width = 30
thunder_storm_cloud_base_height = 23
thunder_storm_cloud_delay = 4
thunder_storm_cloud_y_offset_factor = -2
lightning_strike_base_width = thunder_storm_cloud_base_width
lightning_strike_base_height = thunder_storm_cloud_base_height * 2.65
thunder_storm_cloud_lightning_strike_scale_factor = 8
# Calc the lightning_strike_y_offset_factor based of the thunder_storm_cloud_y_offset_factor
lightning_strike_y_offset_factor = thunder_storm_cloud_y_offset_factor * (thunder_storm_cloud_base_height / lightning_strike_base_height) + ((lightning_strike_base_height - thunder_storm_cloud_base_height) / lightning_strike_base_height)
fountain_base_width = 550
fountain_base_height = 620
fountain_scale_factor = 1.5
fountain_y_offset_factor = 0.1
fountain_flicker_loops = 3
fountain_flicker_dark_loops = 2
black = pygame.Surface((1, 1), pygame.SRCALPHA)
black.fill((0, 0, 0, 255))
darkness_loops = 90
darkness_og_alpha = 0
darkness_alpha_transition_delay = 46
darkness_alpha_transition_frames = 14
chara_smile_base_width = 6
chara_smile_base_height = 6
chara_smile_scale_factor = 25
chara_smile_loops = 70
chara_creepy_base_width = 27
chara_creepy_base_height = 15
chara_creepy_scale_factor = 10
chara_creepy_loops = 23
chara_creepy_zoom_scale = 7
chara_creepy_shake_intensity = 15
static_darkness_fadeout_frames = 10
static_darkness_loops = 93
chara_attack_delay = 2
chara_damage_loops = 20
chara_damage_shake_intensity = 10
hyper_beam_base_width = 320
hyper_beam_base_height = 32
hyper_beam_scale_factor = 10
hyper_beam_loops = 5
hyper_beam_x_offset_factor = 0.01
hyper_beam_y_offset_factor = -0.22


# MARK: Player section

# General
kris_intro_width = 457 
kris_intro_height = 310
kris_intro_x_offset_factor = 0.29
kris_intro_y_offset_factor = 0.02
kris_idle_width = 250
kris_idle_height = 250
kris_idle_x_offset_factor = 0.2
kris_attack_width = 325 
kris_attack_height = 325
kris_attack_x_offset_factor = 0.28
kris_attack_y_offset_factor = 0.14
kris_super_strike_loops = 4
kris_inventory_width = 443
kris_inventory_height = 286
kris_inventory_x_offset_factor = 0.2
kris_inventory_y_offset_factor = 0.02
kris_collect_magic_sound_frame = 2
kris_thinking_delay = 1
kris_hurt_width = 437 
kris_hurt_height = 250
kris_hurt_delay = 2
kris_hurt_x_offset_factor = 0.24
kris_hurt_y_offset_factor = 0.02
icon_size = 40

# Magic section
kris_paralyze_thunderstorm_width = 457 
kris_paralyze_thunderstorm_height = 310
kris_paralyze_thunderstorm_x_offset_factor = 0.2
kris_paralyze_y_offset_factor = 0.02
kris_summon_width = 445 
kris_summon_height = 412
kris_summon_x_offset_factor = 0.2
kris_summon_y_offset_factor = 0.33
kris_water_bed_width = 260
kris_water_bed_height = 260
kris_water_bed_x_offset_factor = 0.29
kris_water_bed_y_offset_factor = 0.02
kris_copy_cat_scale_factor = 7
kris_copy_cat_base_width = 25
kris_copy_cat_base_height = 38
kris_copy_cat_x_offset_factor = 1 / kris_copy_cat_base_width
kris_copy_cat_y_offset_factor = 1 / kris_copy_cat_base_height
kris_hyper_concentration_base_width = 24
kris_hyper_concentration_base_height = 40
kris_hyper_concentration_scale_factor = 7
kris_hyper_concentration_x_offset_factor = 4 / kris_hyper_concentration_base_width
# Eternal Darkness
kris_walk_base_width = 19
kris_walk_base_height = 38
kris_walk_scale_factor = 6.6
kris_walk_loops = 5
kris_walk_delay = 4
kris_walk_y_offset_factor = 1 / kris_walk_base_height
kris_walk_destination = player_hp_bar_center_x + (enemy_hp_bar_center_x - player_hp_bar_center_x) / 2
kris_head_lower_base_width = 19
kris_head_lower_base_height = 38
kris_head_lower_scale_factor = 6.6
kris_head_lower_delay = 5
kris_head_lower_y_offset_factor = 1 / kris_head_lower_base_height
kris_ominous_laugh_base_width = 19
kris_ominous_laugh_base_height = 38
kris_ominous_laugh_scale_factor = 6.6
kris_ominous_laugh_loops = 8
kris_ominous_laugh_delay = 2
kris_ominous_laugh_y_offset_factor = 1 / kris_ominous_laugh_base_height
kris_creepy_laugh_base_width = 24
kris_creepy_laugh_base_height = 47
kris_creepy_laugh_scale_factor = 5.1
kris_creepy_laugh_loops = 13
kris_creepy_laugh_delay = 1
kris_knife_ground_attack_base_width = 40
kris_knife_ground_attack_base_height = 65
kris_knife_ground_attack_scale_factor = 6
kris_knife_ground_thrust_base_width = 40
kris_knife_ground_thrust_base_height = 65
kris_knife_ground_thrust_scale_factor = 6
kris_knife_ground_thrust_loops = 24
kris_knife_ground_x_offset_factor = 0.05
kris_knife_gound_thrust_alpha = 80
kris_knife_ground_og_alpha = 255
kris_knife_gound_thrust_alpha_transition_frames = 0
kris_knife_ground_thrust_alpha_transition_delay = 7
kris_knife_ground_thrust_inverted_fade_out_frames = 10
kris_knife_ground_thrust_inverted_loops = 12
kris_knife_ground_thrust_inverted_fade_in_frames = 10

# MARK: Enemy section
enemy_sleep_delay = 2
enemy_default_hurt_delay = 2
checkers_base_width = 43
checkers_base_height = 77
checkers_sleep_status_x_offset_factor = -0.4
checkers_sleep_status_y_offset_factor = - 0.6
checkers_scale_factor = 4
clover_idle_base_width = 95
clover_idle_base_height = 74
clover_hurt_base_width = 123
clover_hurt_base_height = 83
clover_sleep_status_x_offset_factor = -0.33
clover_sleep_status_y_offset_factor = -0.6
clover_scale_factor = 5
rudinn_ranger_idle_base_width = 35
rudinn_ranger_idle_base_height = 40
rudinn_ranger_attack_base_width = 75
rudinn_ranger_attack_base_height = 50
rudinn_ranger_hurt_base_width = 45
rudinn_ranger_hurt_base_height = 50
rudinn_ranger_sleep_status_x_offset_factor = -0.25
rudinn_ranger_sleep_status_y_offset_factor = -0.6
rudinn_ranger_scale_factor = 5
miss_mizzle_base_width = 65
miss_mizzle_base_height = 74
miss_mizzle_sleep_status_x_offset_factor = -0.45
miss_mizzle_sleep_status_y_offset_factor = -0.57
miss_mizzle_scale_factor = 6
mizzle_idle_base_width = 51
mizzle_idle_base_height = 48
mizzle_idle_delay = 1
mizzle_hurt_base_width = 43
mizzle_hurt_base_height = 44
mizzle_sleep_delay = 3
mizzle_sleep_status_x_offset_factor = -0.42
mizzle_sleep_status_y_offset_factor = -0.42
mizzle_scale_factor = 5
ponman_base_width = 29
ponman_base_height = 44
ponman_idle_delay = 2
ponman_sleep_status_x_offset_factor = -0.33
ponman_sleep_status_y_offset_factor = -0.6
ponman_scale_factor = 5.4
werewire_idle_base_width = 56
werewire_idle_base_height = 71
werewire_idle_y_offset_factor = 0.04
werewire_attack_base_width = 68
werewire_attack_base_height = 78
werewire_attack_x_offset_factor = -0.335
werewire_hurt_base_width = 60
werewire_hurt_base_height = 77
werewire_sleep_base_width = 32
werewire_sleep_base_height = 91
werewire_sleep_delay = 5
werewire_sleep_status_x_offset_factor = -0.33
werewire_sleep_status_y_offset_factor = -0.6
werewire_scale_factor = 5.7
starwalker_base_width = 93
starwalker_base_height = 64
starwalker_sleep_status_x_offset_factor = -0.1
starwalker_sleep_status_y_offset_factor = - 0.2
starwalker_scale_factor = 3.5

# Bosses section
# King 
king_idle_base_width = 75
king_idle_base_height = 75
king_attack_base_width = 120
king_attack_base_height = 89
king_hurt_base_width = 80
king_hurt_base_height = 75
king_sleep_base_width = 68
king_sleep_base_height = 75
king_sleep_delay = 5
king_scale_factor = 4.6
# Jevil 
jevil_base_width = 46
jevil_base_height = 48
jevil_scale_factor = 4
jevil_weakend_width_offset_factor = 0.915
jevil_weakend_height_offset_factor = 0.86
jevil_weakend_x_offset_factor = -0.01
jevil_weakend_y_offset_factor = 0.005
jevil_chaos_width_offset_factor = 0.915
jevil_chaos_height_offset_factor = 0.86
jevil_chaos_x_offset_factor = -0.01
jevil_chaos_y_offset_factor = 0.005
jevil_sleep_status_x_offset_factor = -0.25
jevil_sleep_status_y_offset_factor = -0.6
# Hurt components
jevil_body_base_width = 43
jevil_body_base_height = 22
jevil_head_base_width = 29
jevil_head_base_height = 27
jevil_chain_base_width = 8
jevil_chain_base_height = 8
jevil_chaos_loops = 4
# Spamton NEO
spamton_neo_base_width = 177
spamton_neo_base_height = 253
spamton_neo_scale_factor = 2.3
spamton_neo_idle_x_offset_factor = 0.14
spamton_neo_attack_base_width = 98
spamton_neo_attack_base_height = 84
spamton_neo_attack_scale_factor = 4.5
spamton_neo_attack_x_offset_factor = 0.04
spamton_neo_hurt_base_width = 78
spamton_neo_hurt_base_height = 84
spamton_neo_hurt_scale_factor = 4.5
spamton_neo_hurt_loops = 2
spamton_neo_default_x_offset_factor = 0.18
spamton_neo_sleep_base_width = 78
spamton_neo_sleep_base_height = 84
spamton_neo_sleep_scale_factor = 4.5
spamton_neo_charge_base_width = 78
spamton_neo_charge_base_height = 84
spamton_neo_charge_scale_factor = 4.5
spamton_neo_hyperbeam_base_width = 98
spamton_neo_hyperbeam_base_height = 84
spamton_neo_hyperbeam_scale_factor = 4.5
spamton_neo_sleep_status_x_offset_factor = -0.3
spamton_neo_sleep_status_y_offset_factor = -0.6
# Roaring Knight
roaring_knight_idle_base_width = 100
roaring_knight_idle_base_height = 87
roaring_knight_idle_x_offset_factor = -0.07
roaring_knight_idle_levitation_speed = 14
roaring_knight_idle_levitation_range = 14
roaring_knight_attack_base_width = 117
roaring_knight_attack_base_height = 115
roaring_knight_hurt_base_width = 109
roaring_knight_hurt_base_height = 88
roaring_knight_sleep_base_width = 63
roaring_knight_sleep_base_height = 82
roaring_knight_sleep_delay = 3
roaring_knight_sleep_status_x_offset_factor = -0.24
roaring_knight_sleep_status_y_offset_factor = -0.51
roaring_knight_sleep_afterimage_amount = 5
roaring_knight_sleep_afterimage_speed = 5
roaring_knight_afterimage_spawn_delay = 4
roaring_knight_roar_base_width = 89
roaring_knight_roar_base_height = 85
roaring_knight_channel_roar_loops = 3
roaring_knight_roar_loops = 14
roaring_knight_roar_afterimage_amount = 20
roaring_knight_roar_afterimage_speed = 35
roaring_knight_roar_afterimage_spawn_delay = 1
roaring_knight_roar_afterimage_direction_min = 3
roaring_knight_roar_afterimage_direction_max = 6
roaring_knight_scale_factor = 4

# Shop section
seam_width = 675
seam_height = 545
seam_x = 600 
seam_y = 535
seam_idle_delay = 4
seam_talk_loops = 4
seam_impatient_loops = 2
seam_impatient_delay = 5
seam_laugh_loops = 5

# MARK: Animations




# MARK: Battlefield
sword_slash_animation = Animation(get_animation("Sprites/Battlefield/slash"), sword_slash_width, sword_slash_height, sound = enemy_hurt_sound, sound_frame = sword_slash_sound_frame)
paralyze_lightning_appear_animation = Animation(get_animation("Sprites/Battlefield/paralyze_appear"), lightning_bolt_width * lightnining_bolt_scale_factor, lightning_bolt_base_height * lightnining_bolt_scale_factor, x_offset_factor=paralyzed_x_offset_factor, y_offset_factor=paralyzed_y_offset_factor, sound=paralyze_lightning_appear_sound, sound_frame=paralyze_lightning_appear_sound_frame)
thunderstorm_cloud_appear = Animation(get_animation("Sprites/Battlefield/thunder_storm_cloud_appear"), thunder_storm_cloud_base_width * thunder_storm_cloud_lightning_strike_scale_factor, thunder_storm_cloud_base_height * thunder_storm_cloud_lightning_strike_scale_factor, y_offset_factor=thunder_storm_cloud_y_offset_factor)
burn_flame_appear_animation = Animation(get_animation("Sprites/Battlefield/burn_appear"), burn_flame_width, burn_flame_height, sound = burn_flame_appear_sound, sound_frame = burn_flame_appear_sound_frame, x_offset_factor = burn_flame_x_offset_factor, y_offset_factor = burn_flame_y_offset_factor)
inferno_beam_animation = Animation(get_animation("Sprites/Battlefield/inferno"), inferno_beam_width, inferno_beam_height, inferno_beam_loops, sound = inferno_beam_sound, sound_frame = inferno_beam_sound_frame)
chaos_energy_animation = Animation(get_animation("Sprites/Battlefield/chaos_energy"), chaos_energy_width, chaos_energy_height, x_offset_factor = chaos_energy_x_offset_factor, y_offset_factor = chaos_energy_y_offset_factor, sound = chaos_sound, sound_frame = chaos_sound_frame)
fountain_appear_animation = Animation(get_animation("Sprites/Battlefield/fountain_appear"), fountain_base_width * fountain_scale_factor, fountain_base_height * fountain_scale_factor, y_offset_factor=fountain_y_offset_factor, is_enemy=False)
fountain_flicker_animation = Animation(get_animation("Sprites/Battlefield/fountain_flicker"), fountain_base_width * fountain_scale_factor, fountain_base_height * fountain_scale_factor, fountain_flicker_loops, y_offset_factor=fountain_y_offset_factor, is_enemy=False)
fountain_flicker_darken_animation = Animation(get_animation("Sprites/Battlefield/fountain_flicker_darken"), fountain_base_width * fountain_scale_factor, fountain_base_height * fountain_scale_factor, y_offset_factor=fountain_y_offset_factor, is_enemy=False)
fountain_flicker_dark_animation = Animation(get_animation("Sprites/Battlefield/fountain_flicker_dark"), fountain_base_width * fountain_scale_factor, fountain_base_height * fountain_scale_factor, fountain_flicker_dark_loops, y_offset_factor=fountain_y_offset_factor, is_enemy=False)
darkness_animation = Animation([black], fullscreen=True, loops=darkness_loops, og_alpha=darkness_og_alpha, alpha_transition_delay=darkness_alpha_transition_delay, alpha_transition_frames=darkness_alpha_transition_frames, true_on_top=True)
chara_smile_animation = Animation(get_animation("Sprites/Battlefield/chara_smile"), chara_smile_base_width * chara_smile_scale_factor, chara_smile_base_height * chara_smile_scale_factor, loops=chara_smile_loops, sound=chara_creepy_sound, sound_frame=chara_creepy_sound_frame, center=True, true_on_top=True)
chara_creepy_animation = ShakingZoomAnimation(get_animation("Sprites/Battlefield/chara_creepy"), chara_creepy_base_width * chara_creepy_scale_factor, chara_creepy_base_height * chara_creepy_scale_factor, loops=chara_creepy_loops, sound=chara_jumpscare_sound, sound_frame=chara_jumpscare_sound_frame, center=True, zoom_scale=chara_creepy_zoom_scale, shake_intensity=chara_creepy_shake_intensity, true_on_top=True)
chara_attack_animation = Animation(get_animation("Sprites/Battlefield/chara_attack"), fullscreen=True, delay=chara_attack_delay, sound=chara_attack_sound, sound_frame=chara_attack_sound_frame, true_on_top=True)
chara_damage_animation = ShakingZoomAnimation(get_animation("Sprites/Battlefield/chara_damage"), fullscreen=True, loops=chara_damage_loops, sound=chara_damage_sound, sound_frame=chara_damage_sound_frame, shake_intensity=chara_damage_shake_intensity, true_on_top=True)
static_darkness_animation = Animation([black], fullscreen=True, loops=chara_smile_animation.total_frames + chara_creepy_animation.total_frames + chara_attack_animation.total_frames + chara_damage_animation.total_frames, true_on_top=True)
chara_animation = StackedAnimation([static_darkness_animation, MultiPartAnimation([chara_smile_animation, chara_creepy_animation, chara_attack_animation, chara_damage_animation], dont_play_idle=True)], play_idle_under=True)

# MARK: Backgrounds
battle_background_animation = Animation(get_animation("Sprites/Backgrounds/battle"), fullscreen=True)
king_battle_background_animation = Animation(get_animation("Sprites/Backgrounds/king_battle"), fullscreen=True)
jevil_battle_background_animation = Animation(get_animation("Sprites/Backgrounds/jevil_battle"), fullscreen=True)
spamton_neo_battle_background_animation = Animation(get_animation("Sprites/Backgrounds/spamton_neo_battle"), fullscreen=True)
roaring_knight_background_animation = Animation(get_animation("Sprites/Backgrounds/roaring_knight_battle"), delay=2, fullscreen=True)

# Status effects
paralyzed_animation = Animation(get_animation("Sprites/Battlefield/paralyzed"), lightning_bolt_width * lightnining_bolt_scale_factor, lightning_bolt_base_height * lightnining_bolt_scale_factor, x_offset_factor=paralyzed_x_offset_factor, y_offset_factor=paralyzed_y_offset_factor, loop_infinite=True)
thunder_storm_animation = Animation(get_animation("Sprites/Battlefield/thunder_storm_cloud"), thunder_storm_cloud_base_width * thunder_storm_cloud_lightning_strike_scale_factor, thunder_storm_cloud_base_height * thunder_storm_cloud_lightning_strike_scale_factor, y_offset_factor=thunder_storm_cloud_y_offset_factor, delay=thunder_storm_cloud_delay, loop_infinite=True)
burnt_animation = Animation(get_animation("Sprites/Battlefield/burnt"), burn_flame_width, burn_flame_height, x_offset_factor = burn_flame_x_offset_factor, y_offset_factor = burn_flame_y_offset_factor, delay = burn_flame_delay, loop_infinite = True)
water_ring_animation = Animation(get_animation("Sprites/Battlefield/water_ring", water_ring_alpha), water_ring_width, water_ring_height, is_enemy = False, x_offset_factor = water_ring_x_offset_factor, y_offset_factor = water_ring_y_offset_factor, loop_infinite=True)
asleep_animation = Animation(get_animation("Sprites/Battlefield/sleep"), asleep_width, asleep_height, delay=asleep_delay, loop_infinite=True)
# Damage
lightning_strike_animation = Animation(get_animation("Sprites/Battlefield/lightning_strike"), lightning_strike_base_width * thunder_storm_cloud_lightning_strike_scale_factor, lightning_strike_base_height * thunder_storm_cloud_lightning_strike_scale_factor, y_offset_factor=lightning_strike_y_offset_factor, sound=lightning_strike_sound, sound_frame=lightning_strike_sound_frame)
burn_damage_animation = Animation(get_animation("Sprites/Battlefield/burn_damage"), burn_flame_width, burn_flame_height, x_offset_factor = burn_flame_x_offset_factor, y_offset_factor = burn_flame_y_offset_factor, sound = burn_flame_appear_sound, sound_frame = burn_flame_damage_sound_frame)

# Icons
crit_icon = pygame.transform.scale(pygame.image.load("Sprites/Icons/crit.png"), (icon_size, icon_size))
not_very_effective_icon = pygame.transform.scale(pygame.image.load("Sprites/Icons/not_very_effective.png"), (icon_size, icon_size))
very_effective_icon = pygame.transform.scale(pygame.image.load("Sprites/Icons/very_effective.png"), (icon_size, icon_size))

# MARK: Game Over section
game_over_animation = Animation(get_animation("Sprites/Game_Over"), sound = heart_break_sound, sound_frame = heart_break_sound_frame, fullscreen = True)
game_over_middle_to_left_animation = Animation(get_animation("Sprites/Game_Over/selection/middle_to_left"), fullscreen = True)
game_over_middle_to_right_animation = Animation(get_animation("Sprites/Game_Over/selection/middle_to_right"), fullscreen = True)
game_over_left_to_right_animation = Animation(get_animation("Sprites/Game_Over/selection/left_to_right"), fullscreen = True)
game_over_right_to_left_animation = Animation(get_animation("Sprites/Game_Over/selection/right_to_left"), fullscreen = True)
game_over_select_right_animation = Animation(get_animation("Sprites/Game_Over/selection/select_right"), fullscreen = True)
game_over_select_left_animation = Animation(get_animation("Sprites/Game_Over/selection/select_left"), fullscreen = True, sound = game_over_continue_sound, sound_frame = game_over_continue_sound_frame)


# MARK: Shop section

# Background
shop_background = pygame.transform.scale(pygame.image.load("Sprites/Backgrounds/shop/0.png"), (1920, 1080))

# Seam (he is the shop owner)
seam_idle_animation = Animation(get_animation("Sprites/Seam/idle"), seam_width, seam_height, delay = seam_idle_delay, x = seam_x, y = seam_y, )
seam_talk_animation = Animation(get_animation("Sprites/Seam/talk"), seam_width, seam_height, seam_talk_loops, x = seam_x, y = seam_y)
seam_impatient_animation = Animation(get_animation("Sprites/Seam/impatient"), seam_width, seam_height, seam_impatient_loops, seam_impatient_delay, x = seam_x, y = seam_y)
seam_laugh_animation = Animation(get_animation("Sprites/Seam/laugh"), seam_width, seam_height, seam_laugh_loops, x = seam_x, y = seam_y)


# MARK: Player section




# MARK: Rusty Sword
kris_intro_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_idle"), kris_idle_width, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor, is_enemy = False)
kris_attack_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_super_strike_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_super_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_hurt_rusty_sword_animation = Animation(get_animation("Sprites/Kris/Rusty_Sword/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)

# MARK: Dual Shock
kris_intro_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_idle"), kris_idle_width, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor, is_enemy = False)
kris_attack_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_super_strike_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_super_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_paralyze_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_paralyze"), kris_paralyze_thunderstorm_width, kris_paralyze_thunderstorm_height, x_offset_factor=kris_paralyze_thunderstorm_x_offset_factor, y_offset_factor=kris_paralyze_y_offset_factor, sound=paralyze_snap_sound, sound_frame=paralyze_sound_frame, is_enemy=False)
kris_thunderstorm_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_thunderstorm"), kris_paralyze_thunderstorm_width, kris_paralyze_thunderstorm_height, x_offset_factor=kris_paralyze_thunderstorm_x_offset_factor, y_offset_factor=kris_paralyze_y_offset_factor, sound=thunderstorm_intense_snap_sound, sound_frame=thunderstorm_sound_frame, is_enemy=False)
kris_hurt_dual_shock_animation = Animation(get_animation("Sprites/Kris/Dual_Shock/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)

# MARK: Flaming Hellfire
kris_intro_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_idle"), kris_idle_width + 13, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor + 0.015, is_enemy = False)
kris_attack_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_super_strike_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_super_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_burn_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_burn"), kris_summon_width, kris_summon_height, x_offset_factor = kris_summon_x_offset_factor, y_offset_factor = kris_summon_y_offset_factor, sound = burn_inferno_summon_sound, sound_frame = summon_sound_frame, is_enemy = False)
kris_inferno_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_inferno"), kris_summon_width, kris_summon_height, x_offset_factor = kris_summon_x_offset_factor, y_offset_factor = kris_summon_y_offset_factor, sound = burn_inferno_summon_sound, sound_frame = summon_sound_frame, is_enemy = False)
kris_hurt_flaming_hellfire_animation = Animation(get_animation("Sprites/Kris/Flaming_Hellfire/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)

# MARK: Aqua Marine
kris_intro_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_idle"), kris_idle_width, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor, is_enemy = False)
kris_attack_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_super_strike_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_super_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_water_ring_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_water_ring", water_ring_alpha), water_ring_width, water_ring_height, x_offset_factor = water_ring_x_offset_factor, y_offset_factor = water_ring_y_offset_factor, sound=water_ring_sound, sound_frame=water_ring_sound_frame, play_idle = True, is_enemy = False)
kris_water_bed_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_water_bed"), kris_water_bed_width, kris_water_bed_height, is_enemy = False, x_offset_factor = kris_water_bed_x_offset_factor, y_offset_factor = kris_water_bed_y_offset_factor)
kris_water_bed_aqua_marine_second_part_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_water_bed/second_part"), kris_water_bed_width, kris_water_bed_height, is_enemy = False, x_offset_factor = kris_water_bed_x_offset_factor, y_offset_factor = kris_water_bed_y_offset_factor, sound = water_bed_sound, sound_frame = water_bed_sound_frame)
kris_hurt_aqua_marine_animation = Animation(get_animation("Sprites/Kris/Aqua_Marine/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)

# MARK: Critical Crusher
kris_intro_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_idle"), kris_idle_width, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor, is_enemy = False)
kris_attack_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_stealth_strike_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_stealth_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_copy_cat_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_copy_cat"), kris_copy_cat_base_width * kris_copy_cat_scale_factor, kris_copy_cat_base_height * kris_copy_cat_scale_factor, x_offset_factor=kris_copy_cat_x_offset_factor, y_offset_factor=kris_copy_cat_y_offset_factor, sound=copy_cat_eye_flash_sound, sound_frame=copy_cat_eye_flash_sound_frame, is_enemy = False)
kris_hyper_concentration_critical_crusher_breath_animation = LevitationAnimation(animation=get_animation("Sprites/Kris/Critical_Crusher/battle_hyper_concentration"), width=kris_hyper_concentration_base_width * kris_hyper_concentration_scale_factor, height=kris_hyper_concentration_base_height * kris_hyper_concentration_scale_factor, x_offset_factor=kris_hyper_concentration_x_offset_factor, sound=hyper_concentration_deep_breath_sound, sound_frame=hyper_concentration_deep_breath_sound_frame, is_enemy=False, levitation_speed=10, levitation_range=15)
kris_hurt_critical_crusher_animation = Animation(get_animation("Sprites/Kris/Critical_Crusher/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)

# MARK: Dark Claymore
kris_intro_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_intro"), kris_intro_width, kris_intro_height, x_offset_factor = kris_intro_x_offset_factor, y_offset_factor = kris_intro_y_offset_factor, player = True, is_enemy = False)
kris_idle_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_idle2"), kris_idle_width + 13, kris_idle_height, x_offset_factor = kris_idle_x_offset_factor + 0.015, is_enemy = False)
kris_attack_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_attack"), kris_attack_width, kris_attack_height, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = attack_sound, sound_frame = attack_sound_frame, is_enemy = False)
kris_collect_magic_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_collect_magic"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_collect_magic_sound_frame, is_enemy = False)
kris_thinking_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_thinking"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, loop_infinite = True, delay = kris_thinking_delay, is_enemy = False)
kris_health_potion_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_item/health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_big_health_potion_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_item/Big_health_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = heal_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_strength_potion_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_item/strength_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = strength_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_magic_potion_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_item/magic_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = magic_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_chaos_potion_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_item/chaos_potion"), kris_inventory_width, kris_inventory_height, x_offset_factor = kris_inventory_x_offset_factor, y_offset_factor = kris_inventory_y_offset_factor, sound = glitch_sound, sound_frame = kris_potion_sound_frame, is_enemy = False)
kris_darkened_strike_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_darkened_strike"), kris_attack_width, kris_attack_height, kris_super_strike_loops, x_offset_factor = kris_attack_x_offset_factor, y_offset_factor = kris_attack_y_offset_factor, sound = super_strike_sound, sound_frame = super_strike_sound_frame, is_enemy = False)
kris_curse_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_curse"), kris_summon_width, kris_summon_height, x_offset_factor = kris_summon_x_offset_factor, y_offset_factor = kris_summon_y_offset_factor, sound = curse_fragment_sound, sound_frame = summon_sound_frame, is_enemy = False)
kris_hurt_dark_claymore_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_hurt"), kris_hurt_width, kris_hurt_height, delay = kris_hurt_delay, x_offset_factor = kris_hurt_x_offset_factor, y_offset_factor = kris_hurt_y_offset_factor, is_enemy = False)
# Eternal Darkness
kris_walk_animation = WalkAnimation(get_animation("Sprites/Kris/Dark_Claymore/battle_walk"), kris_walk_base_width * kris_walk_scale_factor, kris_walk_base_height * kris_walk_scale_factor, kris_walk_loops, kris_walk_delay, sounds=[step_sound1, step_sound2], sound_frames=kris_walk_sound_frames, y_offset_factor=kris_walk_y_offset_factor, walk_destination=kris_walk_destination, is_enemy = False)
kris_head_lower_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_head_lower"), kris_head_lower_base_width * kris_head_lower_scale_factor, kris_head_lower_base_height * kris_head_lower_scale_factor, delay=kris_head_lower_delay, y_offset_factor=kris_head_lower_y_offset_factor, is_enemy = False)
kris_ominous_laugh_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_ominous_laugh"), kris_ominous_laugh_base_width * kris_ominous_laugh_scale_factor, kris_ominous_laugh_base_height * kris_ominous_laugh_scale_factor, kris_ominous_laugh_loops, kris_ominous_laugh_delay, light_yagami_laugh_sound, light_yagami_laugh_sound_frame, y_offset_factor=kris_ominous_laugh_y_offset_factor, is_enemy = False)
kris_creepy_laugh_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_creepy_laugh"), kris_creepy_laugh_base_width * kris_creepy_laugh_scale_factor, kris_creepy_laugh_base_height * kris_creepy_laugh_scale_factor, kris_creepy_laugh_loops, kris_creepy_laugh_delay, is_enemy = False)
kris_knife_ground_attack_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_knife_ground_attack"), kris_knife_ground_attack_base_width * kris_knife_ground_attack_scale_factor, kris_knife_ground_attack_base_height * kris_knife_ground_attack_scale_factor, sound=fountain_creation_sound, sound_frame=ground_knife_attack_sound_frame, is_enemy = False)
kris_knife_ground_thrust_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_knife_ground_thrust", kris_knife_gound_thrust_alpha), kris_knife_ground_thrust_base_width * kris_knife_ground_thrust_scale_factor, kris_knife_ground_thrust_base_height * kris_knife_ground_thrust_scale_factor, kris_knife_ground_thrust_loops, x_offset_factor=kris_knife_ground_x_offset_factor, og_alpha=kris_knife_ground_og_alpha, alpha_transition_frames=kris_knife_gound_thrust_alpha_transition_frames, fade_out_frames=kris_knife_ground_thrust_inverted_fade_out_frames, alpha_transition_delay=kris_knife_ground_thrust_alpha_transition_delay, is_enemy = False)
kris_knife_ground_thrust_inverted_animation = Animation(get_animation("Sprites/Kris/Dark_Claymore/battle_knife_ground_thrust_inverted", kris_knife_gound_thrust_alpha), kris_knife_ground_thrust_base_width * kris_knife_ground_thrust_scale_factor, kris_knife_ground_thrust_base_height * kris_knife_ground_thrust_scale_factor, kris_knife_ground_thrust_inverted_loops, x_offset_factor=kris_knife_ground_x_offset_factor, fade_in_frames=kris_knife_ground_thrust_inverted_fade_in_frames , is_enemy = False)
kris_fountain_create_animation = StackedAnimation([MultiPartAnimation([fountain_appear_animation, fountain_flicker_animation, fountain_flicker_darken_animation, fountain_flicker_dark_animation], dont_play_idle=True), MultiPartAnimation([kris_knife_ground_thrust_animation, kris_knife_ground_thrust_inverted_animation], dont_play_idle=True), darkness_animation])

# MARK: Enemies
# Checkers
checkers_idle_animation = Animation(get_animation("Sprites/Enemies/Checkers/idle"), checkers_base_width * checkers_scale_factor, checkers_base_height * checkers_scale_factor)
checkers_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Checkers/attack/1.png"), checkers_base_width * checkers_scale_factor, checkers_base_height * checkers_scale_factor)
checkers_hurt_animation = Animation(get_animation("Sprites/Enemies/Checkers/hurt"), checkers_base_width * checkers_scale_factor, checkers_base_height * checkers_scale_factor, delay=enemy_default_hurt_delay)
checkers_death_animation = Animation(get_animation("Sprites/Enemies/Checkers/death"), checkers_base_width * checkers_scale_factor, checkers_base_height * checkers_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
checkers_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Checkers/sleep"), checkers_base_width * checkers_scale_factor, checkers_base_height * checkers_scale_factor, checkers_sleep_status_x_offset_factor, checkers_sleep_status_y_offset_factor)
# Ponman
ponman_idle_animation = Animation(get_animation("Sprites/Enemies/Ponman/idle"), ponman_base_width * ponman_scale_factor, ponman_base_height * ponman_scale_factor, delay=ponman_idle_delay)
ponman_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Ponman/attack/0.png"), ponman_base_width * ponman_scale_factor, ponman_base_height * ponman_scale_factor)
ponman_hurt_animation = Animation(get_animation("Sprites/Enemies/Ponman/hurt"), ponman_base_width * ponman_scale_factor, ponman_base_height * ponman_scale_factor, delay=enemy_default_hurt_delay)
ponman_death_animation = Animation(get_animation("Sprites/Enemies/Ponman/death"), ponman_base_width * ponman_scale_factor, ponman_base_height * ponman_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
ponman_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Ponman/sleep"), ponman_base_width * ponman_scale_factor, ponman_base_height * ponman_scale_factor, ponman_sleep_status_x_offset_factor, ponman_sleep_status_y_offset_factor)
# Clover
clover_idle_animation = Animation(get_animation("Sprites/Enemies/Clover/idle"), clover_idle_base_width * clover_scale_factor, clover_idle_base_height * clover_scale_factor)
clover_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Clover/attack/1.png"), clover_idle_base_width * clover_scale_factor, clover_idle_base_height * clover_scale_factor)
clover_hurt_animation = Animation(get_animation("Sprites/Enemies/Clover/hurt"), clover_hurt_base_width * clover_scale_factor, clover_hurt_base_height * clover_scale_factor, delay=enemy_default_hurt_delay)
clover_death_animation = Animation(get_animation("Sprites/Enemies/Clover/death"), clover_hurt_base_width * clover_scale_factor, clover_hurt_base_height * clover_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
clover_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Clover/sleep"), clover_idle_base_width * clover_scale_factor, clover_idle_base_height * clover_scale_factor, clover_sleep_status_x_offset_factor, clover_sleep_status_y_offset_factor)
# Rudinn Ranger
rudinn_ranger_idle_animation = Animation(get_animation("Sprites/Enemies/Rudinn_Ranger/idle"), rudinn_ranger_idle_base_width * rudinn_ranger_scale_factor, rudinn_ranger_idle_base_height * rudinn_ranger_scale_factor)
rudinn_ranger_attack_animation = Animation(get_animation("Sprites/Enemies/Rudinn_Ranger/attack"), rudinn_ranger_attack_base_width * rudinn_ranger_scale_factor, rudinn_ranger_attack_base_height * rudinn_ranger_scale_factor)
rudinn_ranger_hurt_animation = Animation(get_animation("Sprites/Enemies/Rudinn_Ranger/hurt"), rudinn_ranger_hurt_base_width * rudinn_ranger_scale_factor, rudinn_ranger_hurt_base_height * rudinn_ranger_scale_factor, delay=enemy_default_hurt_delay)
rudinn_ranger_death_animation = Animation(get_animation("Sprites/Enemies/Rudinn_Ranger/death"), rudinn_ranger_hurt_base_width * rudinn_ranger_scale_factor, rudinn_ranger_hurt_base_height * rudinn_ranger_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
rudinn_ranger_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Rudinn_Ranger/sleep"), rudinn_ranger_idle_base_width * rudinn_ranger_scale_factor, rudinn_ranger_idle_base_height * rudinn_ranger_scale_factor, rudinn_ranger_sleep_status_x_offset_factor, rudinn_ranger_sleep_status_y_offset_factor)
# Miss Mizzle
miss_mizzle_idle_animation = Animation(get_animation("Sprites/Enemies/Miss_Mizzle/idle"), miss_mizzle_base_width * miss_mizzle_scale_factor, miss_mizzle_base_height * miss_mizzle_scale_factor)
miss_mizzle_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Miss_Mizzle/attack/0.png"), miss_mizzle_base_width * miss_mizzle_scale_factor, miss_mizzle_base_height * miss_mizzle_scale_factor)
miss_mizzle_hurt_animation = Animation(get_animation("Sprites/Enemies/Miss_Mizzle/hurt"), miss_mizzle_base_width * miss_mizzle_scale_factor, miss_mizzle_base_height * miss_mizzle_scale_factor, delay=enemy_default_hurt_delay)
miss_mizzle_death_animation = Animation(get_animation("Sprites/Enemies/Miss_Mizzle/death"), miss_mizzle_base_width * miss_mizzle_scale_factor, miss_mizzle_base_height * miss_mizzle_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
miss_mizzle_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Miss_Mizzle/idle"), miss_mizzle_base_width * miss_mizzle_scale_factor, miss_mizzle_base_height * miss_mizzle_scale_factor, miss_mizzle_sleep_status_x_offset_factor, miss_mizzle_sleep_status_y_offset_factor)
# Mizzle
mizzle_idle_animation = Animation(get_animation("Sprites/Enemies/Mizzle/idle"), mizzle_idle_base_width * mizzle_scale_factor, mizzle_idle_base_height * mizzle_scale_factor, delay=mizzle_idle_delay)
mizzle_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Mizzle/attack/0.png"), mizzle_idle_base_width * mizzle_scale_factor, mizzle_idle_base_width * mizzle_scale_factor)
mizzle_hurt_animation = Animation(get_animation("Sprites/Enemies/Mizzle/hurt"), mizzle_hurt_base_width * mizzle_scale_factor, mizzle_hurt_base_height * mizzle_scale_factor, delay=enemy_default_hurt_delay)
mizzle_death_animation = Animation(get_animation("Sprites/Enemies/Mizzle/death"), mizzle_hurt_base_width * mizzle_scale_factor, mizzle_hurt_base_height * mizzle_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
mizzle_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Mizzle/idle"), mizzle_idle_base_width * mizzle_scale_factor, mizzle_idle_base_height * mizzle_scale_factor, mizzle_sleep_status_x_offset_factor, mizzle_sleep_status_y_offset_factor, delay=mizzle_sleep_delay)
# Werewire
werewire_idle_animation = Animation(get_animation("Sprites/Enemies/Werewire/idle"), werewire_idle_base_width * werewire_scale_factor, werewire_idle_base_height * werewire_scale_factor, y_offset_factor=werewire_idle_y_offset_factor)
werewire_attack_animation = Animation(get_animation("Sprites/Enemies/Werewire/attack"), werewire_attack_base_width * werewire_scale_factor, werewire_attack_base_height * werewire_scale_factor, x_offset_factor=werewire_attack_x_offset_factor)
werewire_hurt_animation = Animation(get_animation("Sprites/Enemies/Werewire/hurt"), werewire_hurt_base_width * werewire_scale_factor, werewire_hurt_base_height * werewire_scale_factor, delay=enemy_default_hurt_delay)
werewire_death_animation = Animation(get_animation("Sprites/Enemies/Werewire/death"), werewire_hurt_base_width * werewire_scale_factor, werewire_hurt_base_height * werewire_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
werewire_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Werewire/sleep"), werewire_sleep_base_width * werewire_scale_factor, werewire_sleep_base_height * werewire_scale_factor, werewire_sleep_status_x_offset_factor, werewire_sleep_status_y_offset_factor, delay=werewire_sleep_delay)
# Starwalker
starwalker_idle_animation = Animation(get_animation("Sprites/Enemies/Starwalker/idle"), starwalker_base_width * starwalker_scale_factor, starwalker_base_height * starwalker_scale_factor)
starwalker_attack_animation = DefaultEnemyAttackAnimation(pygame.image.load("Sprites/Enemies/Starwalker/attack/1.png"), starwalker_base_width * starwalker_scale_factor, starwalker_base_height * starwalker_scale_factor)
starwalker_hurt_animation = Animation(get_animation("Sprites/Enemies/Starwalker/hurt"), starwalker_base_width * starwalker_scale_factor, starwalker_base_height * starwalker_scale_factor, delay=enemy_default_hurt_delay)
starwalker_death_animation = Animation(get_animation("Sprites/Enemies/Starwalker/death"), starwalker_base_width * starwalker_scale_factor, starwalker_base_height * starwalker_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
starwalker_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Starwalker/sleep"), starwalker_base_width * starwalker_scale_factor, starwalker_base_height * starwalker_scale_factor, starwalker_sleep_status_x_offset_factor, starwalker_sleep_status_y_offset_factor)

# Bosses
# King
king_idle_animation = Animation(get_animation("Sprites/Enemies/King/idle"), king_idle_base_width * king_scale_factor, king_idle_base_height * king_scale_factor)
king_attack_animation = Animation(get_animation("Sprites/Enemies/King/attack"), king_attack_base_width * king_scale_factor, king_attack_base_height * king_scale_factor)
king_hurt_animation = Animation(get_animation("Sprites/Enemies/King/hurt"), king_hurt_base_width * king_scale_factor, king_hurt_base_height * king_scale_factor)
king_death_animation = Animation(get_animation("Sprites/Enemies/King/death"), king_hurt_base_width * king_scale_factor, king_hurt_base_height * king_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
king_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/King/sleep"), king_sleep_base_width * king_scale_factor, king_sleep_base_height * king_scale_factor, delay=king_sleep_delay, sleep_status_x_offset_factor=-0.2, sleep_status_y_offset_factor=-0.4)
# Jevil  
jevil_idle_animation = Animation(get_animation("Sprites/Enemies/Jevil/idle"), jevil_base_width * jevil_scale_factor, jevil_base_height * jevil_scale_factor)
jevil_weakend_animation = JevilWeakendIdleAnimation(get_animation("Sprites/Enemies/Jevil/weakend"), jevil_base_width * jevil_scale_factor * jevil_weakend_width_offset_factor, jevil_base_height * jevil_scale_factor * jevil_weakend_height_offset_factor, jevil_sleep_status_x_offset_factor, jevil_sleep_status_y_offset_factor, jevil_weakend_x_offset_factor, jevil_weakend_y_offset_factor)
jevil_attack_animation = Animation(get_animation("Sprites/Enemies/Jevil/attack"), jevil_base_width * jevil_scale_factor, jevil_base_height * jevil_scale_factor, sound = jevil_oh_sound, sound_frame = jevil_oh_sound_frame)
# Hurt components
jevil_head_left = pygame.transform.scale(pygame.image.load("Sprites/Enemies/Jevil/hurt/head_left.png"), (jevil_head_base_width * jevil_scale_factor, jevil_head_base_height * jevil_scale_factor))
jevil_head = pygame.transform.scale(pygame.image.load("Sprites/Enemies/Jevil/hurt/head.png"), (jevil_head_base_width * jevil_scale_factor, jevil_head_base_height * jevil_scale_factor)) 
jevil_head_right = pygame.transform.scale(pygame.image.load("Sprites/Enemies/Jevil/hurt/head_right.png"), (jevil_head_base_width * jevil_scale_factor, jevil_head_base_height * jevil_scale_factor))
jevil_body = pygame.transform.scale(pygame.image.load("Sprites/Enemies/Jevil/hurt/body.png"), (jevil_body_base_width * jevil_scale_factor, jevil_body_base_height * jevil_scale_factor))
jevil_chain = pygame.transform.scale(pygame.image.load("Sprites/Enemies/Jevil/hurt/chain.png"), (jevil_chain_base_width * jevil_scale_factor, jevil_chain_base_height * jevil_scale_factor))
#
jevil_hurt_animation = JevilHurtAnimation(jevil_head_left, jevil_head, jevil_head_right, jevil_body, jevil_chain)
jevil_laugh_animation = Animation(get_animation("Sprites/Enemies/Jevil/laugh"), jevil_base_width * jevil_scale_factor * jevil_chaos_width_offset_factor, jevil_base_height * jevil_scale_factor * jevil_chaos_height_offset_factor, jevil_chaos_loops, x_offset_factor=jevil_chaos_x_offset_factor, y_offset_factor=jevil_chaos_y_offset_factor, sound=jevil_laugh_sound, sound_frame=jevil_laugh_sound_frame)
jevil_death_animation = Animation(get_animation("Sprites/Enemies/Jevil/death"), jevil_base_width * jevil_scale_factor * jevil_chaos_width_offset_factor, jevil_base_height * jevil_scale_factor * jevil_chaos_height_offset_factor, x_offset_factor=jevil_chaos_x_offset_factor, y_offset_factor=jevil_chaos_y_offset_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
jevil_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Jevil/sleep"), jevil_base_width * jevil_scale_factor, jevil_base_height * jevil_scale_factor, jevil_sleep_status_x_offset_factor, jevil_sleep_status_y_offset_factor)
# Spamton NEO 
spamton_neo_idle_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/idle"), spamton_neo_base_width * spamton_neo_scale_factor, spamton_neo_base_height * spamton_neo_scale_factor, x_offset_factor=spamton_neo_idle_x_offset_factor)
spamton_neo_attack_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/attack"), spamton_neo_attack_base_width * spamton_neo_attack_scale_factor, spamton_neo_attack_base_height * spamton_neo_attack_scale_factor, x_offset_factor=spamton_neo_attack_x_offset_factor)
spamton_neo_hurt_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/hurt"), spamton_neo_hurt_base_width * spamton_neo_hurt_scale_factor, spamton_neo_hurt_base_height * spamton_neo_hurt_scale_factor, spamton_neo_hurt_loops, x_offset_factor=spamton_neo_default_x_offset_factor)
spamton_neo_death_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/death"), spamton_neo_hurt_base_width * spamton_neo_hurt_scale_factor, spamton_neo_hurt_base_height * spamton_neo_hurt_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame, x_offset_factor=spamton_neo_default_x_offset_factor)
spamton_neo_sleep_animation = SleepAnimation(get_animation("Sprites/Enemies/Spamton_NEO/sleep"), spamton_neo_sleep_base_width * spamton_neo_sleep_scale_factor, spamton_neo_sleep_base_height * spamton_neo_sleep_scale_factor, x_offset_factor=spamton_neo_default_x_offset_factor, sleep_status_x_offset_factor=spamton_neo_sleep_status_x_offset_factor, sleep_status_y_offset_factor=spamton_neo_sleep_status_y_offset_factor)
spamton_neo_rest_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/rest"), spamton_neo_charge_base_width * spamton_neo_charge_scale_factor, spamton_neo_charge_base_height * spamton_neo_charge_scale_factor, x_offset_factor=spamton_neo_default_x_offset_factor, loop_infinite=True)
spamton_neo_gun_raise_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/hyperbeam_gun_raise"), spamton_neo_hyperbeam_base_width * spamton_neo_hyperbeam_scale_factor, spamton_neo_hyperbeam_base_height * spamton_neo_hyperbeam_scale_factor, x_offset_factor=spamton_neo_attack_x_offset_factor)
spamton_neo_gun_charge_animaton = Animation(get_animation("Sprites/Enemies/Spamton_NEO/hyperbeam_charge"), spamton_neo_hyperbeam_base_width * spamton_neo_hyperbeam_scale_factor, spamton_neo_hyperbeam_base_height * spamton_neo_hyperbeam_scale_factor, x_offset_factor=spamton_neo_attack_x_offset_factor, loop_infinite=True)
spamton_neo_hyper_beam_charge_animation = MultiPartAnimation([spamton_neo_gun_raise_animation, spamton_neo_gun_charge_animaton], is_enemy=True, dont_play_idle=True)
spamton_neo_laugh_animation = Animation(get_animation("Sprites/Enemies/Spamton_NEO/hyperbeam_fire"), spamton_neo_hyperbeam_base_width * spamton_neo_hyperbeam_scale_factor, spamton_neo_hyperbeam_base_height * spamton_neo_hyperbeam_scale_factor, x_offset_factor=spamton_neo_attack_x_offset_factor)
hyper_beam_animation = Animation(get_animation("Sprites/Battlefield/hyper_beam"), hyper_beam_base_width * hyper_beam_scale_factor, hyper_beam_base_height * hyper_beam_scale_factor, hyper_beam_loops, x_offset_factor=hyper_beam_x_offset_factor, y_offset_factor=hyper_beam_y_offset_factor, sound=hyper_beam_sound, sound_frame=hyper_beam_sound_frame, beam=True, reference_animation=spamton_neo_laugh_animation, on_top=True)
spamton_neo_hyper_beam_fire_animation = MultiPartAnimation([spamton_neo_laugh_animation, hyper_beam_animation], play_last_frame=True)
# Roaring Knight (Secret Boss)
roaring_knight_idle_animation = AfterimageLevitationAnimation(animation=get_animation("Sprites/Enemies/Roaring_Knight/idle"), width=roaring_knight_idle_base_width * roaring_knight_scale_factor, height=roaring_knight_idle_base_height * roaring_knight_scale_factor, x_offset_factor=roaring_knight_idle_x_offset_factor, levitation_speed=roaring_knight_idle_levitation_speed, levitation_range=roaring_knight_idle_levitation_range)
roaring_knight_attack_animation = Animation(get_animation("Sprites/Enemies/Roaring_Knight/attack"), roaring_knight_attack_base_width * roaring_knight_scale_factor, roaring_knight_attack_base_height * roaring_knight_scale_factor, sound=roaring_knight_attack_sound, sound_frame=roaring_knight_attack_sound_frame)
roaring_knight_hurt_animation = Animation(get_animation("Sprites/Enemies/Roaring_Knight/hurt"), roaring_knight_hurt_base_width * roaring_knight_scale_factor, roaring_knight_hurt_base_height * roaring_knight_scale_factor, sound=[roaring_knight_hurt_sound, roaring_knight_hurt2_sound], sound_frame=roaring_knight_hurt_sound_frame)
roaring_knight_death_animation = Animation(get_animation("Sprites/Enemies/Roaring_Knight/death"), roaring_knight_hurt_base_width * roaring_knight_scale_factor, roaring_knight_hurt_base_height * roaring_knight_scale_factor, sound=enemy_death_sound, sound_frame=enemy_death_sound_frame)
roaring_knight_sleep_animation = AfterimageSleepAnimation(animation=get_animation("Sprites/Enemies/Roaring_Knight/sleep"), width=roaring_knight_sleep_base_width * roaring_knight_scale_factor, height=roaring_knight_sleep_base_height * roaring_knight_scale_factor, delay=roaring_knight_sleep_delay, sleep_status_x_offset_factor=roaring_knight_sleep_status_x_offset_factor, sleep_status_y_offset_factor=roaring_knight_sleep_status_y_offset_factor, afterimage_amount=roaring_knight_sleep_afterimage_amount, afterimage_speed=roaring_knight_sleep_afterimage_speed, afterimage_spawn_delay=roaring_knight_afterimage_spawn_delay)
roaring_knight_chanel_roar_animation = Animation(get_animation("Sprites/Enemies/Roaring_Knight/channel_roar"), roaring_knight_roar_base_width * roaring_knight_scale_factor, roaring_knight_roar_base_height * roaring_knight_scale_factor, roaring_knight_channel_roar_loops)
roaring_knight_roar_animation = MultiPartAnimation([roaring_knight_chanel_roar_animation, AfterimageAnimation(animation=get_animation("Sprites/Enemies/Roaring_Knight/roar"), width=roaring_knight_roar_base_width * roaring_knight_scale_factor, height=roaring_knight_roar_base_height * roaring_knight_scale_factor, loops=roaring_knight_roar_loops, sound=roaring_knight_roar_sound, sound_frame=roaring_knight_roar_sound_frame, afterimage_amount=roaring_knight_roar_afterimage_amount, afterimage_speed=roaring_knight_roar_afterimage_speed, afterimage_spawn_delay=roaring_knight_roar_afterimage_spawn_delay, afterimage_direction_min=roaring_knight_roar_afterimage_direction_min, afterimage_direction_max=roaring_knight_roar_afterimage_direction_max, has_random_afterimages=True)], is_enemy=True, dont_play_idle=True)