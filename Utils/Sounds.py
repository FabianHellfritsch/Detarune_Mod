import pygame

# Sound frames
attack_sound_frame = 0
sword_slash_sound_frame = 0
kris_potion_sound_frame = 4
super_strike_sound_frame = 0
inferno_beam_sound_frame = 0
summon_sound_frame = 3
burn_flame_appear_sound_frame = 0
burn_flame_damage_sound_frame = 0
water_bed_sound_frame = 2
jevil_hurt_sound_frame = 0
jevil_oh_sound_frame = 1
jevil_laugh_sound_frame = 0
chaos_sound_frame = 1
enemy_death_sound_frame = 0
water_ring_sound_frame = 0
paralyze_sound_frame = 2
thunderstorm_sound_frame = 9
paralyze_lightning_appear_sound_frame = 0
lightning_strike_sound_frame = 0
copy_cat_eye_flash_sound_frame = 6
hyper_concentration_deep_breath_sound_frame = 0
light_yagami_laugh_sound_frame = 1
ground_knife_attack_sound_frame = 0
kris_walk_sound_frames = [0, 2]
heart_break_sound_frame = 2
game_over_continue_sound_frame = 0
chara_creepy_sound_frame = 0
chara_jumpscare_sound_frame = 0
chara_attack_sound_frame = 0
chara_damage_sound_frame = 0
hyper_beam_sound_frame = 0
roaring_knight_attack_sound_frame = 2
roaring_knight_roar_sound_frame = 0
roaring_knight_hurt_sound_frame = 0

# Sounds
attack_sound = pygame.mixer.Sound("Sounds/attack.mp3")
super_strike_sound = pygame.mixer.Sound("Sounds/super_strike.wav")
enemy_hurt_sound = pygame.mixer.Sound("Sounds/enemy_hurt.wav")
player_hurt_sound = pygame.mixer.Sound("Sounds/player_hurt.wav")
heal_sound = pygame.mixer.Sound("Sounds/heal.wav")
magic_sound = pygame.mixer.Sound("Sounds/magic.wav")
strength_sound = pygame.mixer.Sound("Sounds/snd_boost.wav")
select_sound = pygame.mixer.Sound("Sounds/snd_select.wav")
exit_sound = pygame.mixer.Sound("Sounds/snd_exit.wav")
equip_sound = pygame.mixer.Sound("Sounds/snd_equip.wav")
enemy_death_sound = pygame.mixer.Sound("Sounds/snd_enemy_death.wav")
meme_death_sound = pygame.mixer.Sound("Sounds/snd_meme_death.wav")
game_over_continue_sound = pygame.mixer.Sound("Sounds/game_over_continue.mp3")
heart_break_sound = pygame.mixer.Sound("Sounds/snd_heart_break.wav")
jevil_random_mid_battle_sounds = [pygame.mixer.Sound("Sounds/snd_joker_anything.wav"), pygame.mixer.Sound("Sounds/snd_joker_chaos.wav"), pygame.mixer.Sound("Sounds/snd_joker_neochaos.wav"), pygame.mixer.Sound("Sounds/snd_joker_metamorphosis.wav")]
jevil_oh_sound = pygame.mixer.Sound("Sounds/snd_joker_oh.wav")
jevil_hurt_sound1 = pygame.mixer.Sound("Sounds/snd_joker_ha0.wav")
jevil_hurt_sound2 = pygame.mixer.Sound("Sounds/snd_joker_ha1.wav")
jevil_laugh_sound = pygame.mixer.Sound("Sounds/snd_joker_laugh0.wav")
chaos_sound = pygame.mixer.Sound("Sounds/chaos.wav")
glitch_sound = pygame.mixer.Sound("Sounds/glitch.wav")
lightning_strike_sound = pygame.mixer.Sound("Sounds/lightning_strike.wav")
creepy_laugh_sound = pygame.mixer.Sound("Sounds/creepy_laugh.wav")
light_yagami_laugh_sound = pygame.mixer.Sound("Sounds/light_yagami_laugh.mp3")
fountain_creation_sound = pygame.mixer.Sound("Sounds/fountain_creation.mp3")
step_sound1 = pygame.mixer.Sound("Sounds/step1.mp3")
step_sound2 = pygame.mixer.Sound("Sounds/step2.mp3")
chara_creepy_sound = pygame.mixer.Sound("Sounds/chara_creepy.mp3")
chara_jumpscare_sound = pygame.mixer.Sound("Sounds/chara_jumpscare.mp3")
chara_attack_sound = pygame.mixer.Sound("Sounds/chara_attack.mp3")
chara_damage_sound = pygame.mixer.Sound("Sounds/chara_damage.mp3")
hyper_beam_sound = pygame.mixer.Sound("Sounds/hyper_beam.mp3")
roaring_knight_attack_sound = pygame.mixer.Sound("Sounds/roaring_knight_attack.wav")
roaring_knight_roar_sound = pygame.mixer.Sound("Sounds/roaring_knight_roar.wav")
roaring_knight_hurt_sound = pygame.mixer.Sound("Sounds/roaring_knight_hurt.wav")
roaring_knight_hurt2_sound = pygame.mixer.Sound("Sounds/roaring_knight_hurt2.wav")
game_beaten_sound = pygame.mixer.Sound("Sounds/snd_won.wav")

# Player magic
# Dual Shock
paralyze_snap_sound = pygame.mixer.Sound("Sounds/snap.mp3")
thunderstorm_intense_snap_sound = pygame.mixer.Sound("Sounds/intense_snap.mp3")
paralyze_lightning_appear_sound = pygame.mixer.Sound("Sounds/lightning_appear.mp3")

# Flaming Hellfire
burn_inferno_summon_sound = pygame.mixer.Sound("Sounds/summon.mp3")
inferno_beam_sound = pygame.mixer.Sound("Sounds/inferno.mp3")
burn_flame_appear_sound = pygame.mixer.Sound("Sounds/flame_appear.mp3")

# Aqua Marine
water_ring_sound = pygame.mixer.Sound("Sounds/water_ring_appear.wav")
water_bed_sound = pygame.mixer.Sound("Sounds/lullaby.wav")

# Critical Crusher
copy_cat_eye_flash_sound = pygame.mixer.Sound("Sounds/eye_flash.wav")
hyper_concentration_deep_breath_sound = pygame.mixer.Sound("Sounds/deep_breath.mp3")

# Dark Claymore
curse_fragment_sound = pygame.mixer.Sound("Sounds/curse_fragment.wav")