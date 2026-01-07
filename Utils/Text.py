import pygame

pygame.init()
        
# Text Variables
custom_font = pygame.font.Font("Text/deltarune.ttf", 44)
shop_font = pygame.font.Font("Text/deltarune.ttf", 27)
mana_font = pygame.font.Font("Text/deltarune.ttf", 70)
stats_font = pygame.font.Font("Text/deltarune.ttf", 29)
textbox = pygame.image.load("Text/undertale_text_box.png")
textbox = pygame.transform.scale(textbox, (594 * 1.8, 168 * 1.7))
text_color = (255, 255, 255) 
text_left = [custom_font.render(line,True,text_color) for line in ["1 = Attack", "3 = Inventory"]]
text_right = [custom_font.render(line,True,text_color) for line in ["2 = Magic", "4 = Collect Magic"]]
text_infos = []
x_text = 425
y_text = 770

class TextInfo:
    def __init__(self, lines, is_important=False):
        self.lines = lines
        self.is_important = is_important
    
    def lock(self):
        import Spiel

        self.is_important = False
        Spiel.text_info_lock_timer = 13

# Text Methods
def add_text_info(text, is_important=False):
    global text_infos

    # Makes sure that the text fits into the textbox
    def check_text_length(text):
        # If the text is less than or equal to 40 characters, return it as is
        if len(text) <= 40:
            return TextInfo([custom_font.render(text, True, text_color)], is_important)
        
        # Initialize a list to hold the formatted lines
        lines = []
        
        # Process the text in chunks of up to 30 characters
        while len(text) > 0:
            # Determine the current chunk length
            current_chunk = text[:30]
            
            # Find the last space within the current chunk
            last_space_index = current_chunk.rfind(" ")
            
            # If there's a space, we can split there; otherwise, take the whole chunk
            if last_space_index != -1 and len(text) > 30:
                lines.append(current_chunk[:last_space_index])
                text = text[last_space_index + 1:]  # Move past the space
            else:
                lines.append(current_chunk)
                text = text[30:]  # Remove the processed chunk

        # Join the lines with newline characters
        return TextInfo([custom_font.render(line, True, text_color) for line in lines], is_important)
    text_infos.append(check_text_length(text))

def remove_text_info():
    text_infos.pop(0)

def count_text_infos():
    return len(text_infos)

def set_text(text_left_s, text_right_s):
    global text_left, text_right

    text_left = [custom_font.render(text,True,text_color) for text in text_left_s]
    text_right = [custom_font.render(text,True,text_color) for text in text_right_s]

def reset_text():
    global text_left, text_right

    lines = ["1 = Attack", "3 = Inventory"]
    text_left = [custom_font.render(line, True, text_color) for line in lines]  # ✅ List of surfaces
    lines = ["2 = Magic", "4 = Collect Magic"]
    text_right = [custom_font.render(line, True, text_color) for line in lines]

 # Inventory section
def update_inventory_text():
    from Spiel import player
    
    if not player.chaos_inventory:
        text_left = [f"1 = {player.inventory['Health Potion']}x Health Potion", f"3 = {player.inventory['Strength Potion']}x Strength Potion", "5 = Swords"]
        text_right = [f"2 = {f'{player.inventory['Big Health Potion']}x Big Health Potion' if player.boss_counter >= 1 else '[locked]'}", f"4 = {f'{player.inventory['Magic Potion']}x Magic Potion' if player.boss_counter >= 2 else '[locked]'}", "0 = exit"]
    else:
        text_left = [obfuscate_string(f"1 = {player.inventory['Health Potion']}x Health Potion"), obfuscate_string(f"3 = {player.inventory['Strength Potion']}x Strength Potion"), "5 = Swords"]
        text_right = [obfuscate_string(f"2 = {f'{player.inventory['Big Health Potion']}x Big Health Potion' if player.boss_counter >= 1 else '[locked]'}"), obfuscate_string(f"4 = {f'{player.inventory['Magic Potion']}x Magic Potion' if player.boss_counter >= 2 else '[locked]'}"), "0 = exit"]
    set_text(text_left, text_right)

# Sword inventory
def update_sword_inventory_text():
    global text_left, text_right
    from Spiel import text_color, custom_font, player

    def get_sword_inventory_text_side(get_right):
        lines = []
        counter = 2 if get_right else 1
        skip_one = True if get_right else False
        for sword in player.get_owned_swords():
            if skip_one:
                skip_one = False
            else:
                if player.sword_inventory[sword] == 1:
                    lines.append(f"{counter} = {sword} {"" if player.selected_sword.name != sword else "(e)"}")
                    counter += 2
                    skip_one = True
        if len(player.get_owned_swords()) % 2 == (1 if get_right else 0):
            lines.append("0 = exit")
        return [custom_font.render(line, True, text_color) for line in lines]

    text_left = get_sword_inventory_text_side(False)
    text_right = get_sword_inventory_text_side(True)

# Magic section
def update_magic_text():
    global text_left, text_right
    from Spiel import player

    # Left side
    lines_left = [f"mp: {player.mp}"]
    for magic_attack in player.selected_sword.magic_attacks:
        if not (not player.has_black_shard and player.selected_sword.name == "Dark Claymore" and "Eternal Darkness" in magic_attack):
            lines_left.append(magic_attack)
    text_left = [custom_font.render(line, True, text_color) for line in lines_left]

def update_shop_text():
    global text_left, text_right
    from Spiel import player, is_roaring_knight_unlocked

    # Left side
    lines_left = [
        f"your gold: {player.gold}g",
        "----------------------------------------------------",
        "",
        "stat buffs:",
        "1 = attack up 20g",
        "2 = hp up 20g",
        "",
        "equipment:",
        f"3 = {'Dual Shock 15 g' if player.sword_inventory['Dual Shock'] == 0 else '[sold]'}",
        f"4 = {'Flaming Hellfire 15 g' if player.sword_inventory['Flaming Hellfire'] == 0 else '[sold]'}",
        f"5 = {'Aqua Marine 15 g' if player.sword_inventory['Aqua Marine'] == 0 else '[sold]'}",
        f"6 = {'[locked]' if player.boss_counter < 1 else ('Critical Crusher 25 g' if player.sword_inventory['Critical Crusher'] == 0 else '[sold]')}",
        f"7 = {'[locked]' if player.boss_counter < 2 else ('Dark Claymore 50 g' if player.sword_inventory['Dark Claymore'] == 0 else '[sold]')}",
        f"8 {'=' if player.armor != 3 else '//'} {'Chain Armor 5g' if player.armor == 0 else 'Iron Armor 25g' if player.armor == 1 else 'Diamond Armor 45g' if player.armor == 2 else 'armor maxed out'}"
    ]
    text_left = [shop_font.render(line, True, text_color) for line in lines_left]

    # Right side
    lines_right = [
        "",
        "",
        "",
        "Potions:",
        "a = Health Potion 3g",
        f"s = {'Big Health Potion 7g' if player.boss_counter >= 1 else '[locked]'}",
        "d = Strength Potion 8g",
        f"f = {'Magic Potion 10g' if player.boss_counter >= 2 else '[locked]'}",
        "",
        "",
        "",
        "",
        "" if not is_roaring_knight_unlocked or player.has_black_shard else "r = ???",
        "0 = Leave Shop"
    ]
    text_right = [shop_font.render(line, True, (136, 0, 21)) if line == "r = ???" else shop_font.render(line, True, text_color) for line in lines_right]

def show_current_text(x_offset = 0, y_offset = 0, width_offset = 0, height_offset = 0):
    global x_text, y_text, textbox, text_left, text_right, show_magic_menu, show_inventory_menu, show_sword_menu, show_shop_menu, show_shop_visit_choice, question_text
    from Spiel import player_turn, input_blocked, show_magic_menu, show_inventory_menu, show_sword_menu, show_shop_menu, show_shop_visit_choice, question_text, text_info_lock_timer
    from Utils.Animation import show
    
    textbox = pygame.transform.scale(textbox, (594 * 1.8 + width_offset, 168 * 1.7 + height_offset))

    # Show Text if there is any
    if len(text_infos) > 0:
        show(textbox, (x_text + x_offset, y_text + y_offset))
        y_pos = 0
        current_text_info = text_infos[0]

        # Calc start y_pos based on height of all lines
        for line in current_text_info.lines:
            y_pos -= line.get_height() / 2
        y_pos += current_text_info.lines[-1].get_height() / 2

        if current_text_info.is_important: current_text_info.lock()
        for line in current_text_info.lines:
            show(line, (x_text + textbox.get_width() / 2 - line.get_width() / 2 + x_offset, y_text + y_offset + y_pos + textbox.get_height() / 2 - line.get_height() / 2))
            y_pos += line.get_height()
    elif show_magic_menu:
        show(textbox, (x_text + x_offset, y_text + y_offset))
        
        # Display text_left elements
        y_pos = y_text + 80 + y_offset - text_left[0].get_height()
        for line_surface in text_left:
            show(line_surface, (x_text + 50 + x_offset, y_pos))
            y_pos += line_surface.get_height() 

        # Display exit text
        show(custom_font.render("0 = exit", True, text_color), (x_text + 870 + x_offset, y_text + 200 + y_offset))
        y_pos += line_surface.get_height() 
    elif show_inventory_menu or show_sword_menu or show_shop_menu:
        show(textbox, (x_text + x_offset, y_text + y_offset))
        
        # Display text_left elements
        y_pos = y_text + 80 + y_offset
        for line_surface in text_left:
            show(line_surface, (x_text + 50 + x_offset, y_pos))
            y_pos += line_surface.get_height() 

        # Display text_right elements
        y_pos = y_text + 80 + y_offset
        for line_surface in text_right:
            show(line_surface, (x_text + 550 + x_offset, y_pos))
            y_pos += line_surface.get_height() 
    elif show_shop_visit_choice:
        x_middle = x_text + (textbox.get_width() - question_text.get_width()) / 2
        show(textbox, (x_text + x_offset, y_text + y_offset))
        show(question_text, (x_middle + x_offset, y_text + 80 + y_offset))
        
        # Display text_left elements
        y_pos = y_text + 180 + y_offset
        for line_surface in text_left:
            show(line_surface, (x_text + 280 + x_offset, y_pos))
            y_pos += line_surface.get_height() 

        # Display text_right elements
        y_pos = y_text + 180 + y_offset
        for line_surface in text_right:
            show(line_surface, (x_text + 680 + x_offset, y_pos))
            y_pos += line_surface.get_height() 
    elif player_turn and not input_blocked:
        show(textbox, (x_text + x_offset, y_text + y_offset))
        
        # Display text_left elements
        y_pos = y_text + 80 + y_offset
        for line_surface in text_left:
            show(line_surface, (x_text + 50 + x_offset, y_pos))
            y_pos += line_surface.get_height() + 10

        # Display text_right elements
        y_pos = y_text + 80 + y_offset
        for line_surface in text_right:
            show(line_surface, (x_text + 550 + x_offset, y_pos))
            y_pos += line_surface.get_height() + 10

    # Current status menu for the shop
    if show_shop_menu:
        from Spiel import player

        status_menu = pygame.transform.scale(textbox, (594 * 1 + width_offset, 168 * 1.7 + height_offset))
        show(status_menu, (x_text + x_offset + 950, y_text + y_offset))
        text_current_status = [stats_font.render(line, True, text_color) for line in 
                               ["Current Status:",
                                "---------------------", 
                               f"ATK: {player.atk}{" x 1,35 (Black Shard)" if player.has_black_shard else ""}",
                               f"Max HP: {player.max_hp}", 
                               "---------------------", 
                               f"Health Potions: x{player.inventory['Health Potion']}", 
                               f"Big Health Potions: x{player.inventory['Big Health Potion']}" if player.boss_counter >= 1 else "[locked]", 
                               f"Strength Potions: x{player.inventory['Strength Potion']}",
                               f"Magic Potions: x{player.inventory['Magic Potion']}" if player.boss_counter >= 2 else "[locked]", 
                               "---------------------", 
                               f"Armor: {player.get_armor_name()}"]]
        y_pos = y_text + 80 + y_offset
        for line_surface in text_current_status:
            show(line_surface, (x_text + 1000 + x_offset, y_pos))
            y_pos += line_surface.get_height() 

def obfuscate_string(input_string):
    obfuscation_map = {
        'A': '4', 'B': '8', 'E': '3', 'G': '6', 'I': '!', 'L': '1', 'O': '0', 'S': '$', 'T': '7', 'Z': '2',
        'a': '@', 'b': '8', 'e': '3', 'g': '9', 'i': '!', 'l': '1', 'o': '0', 's': '$', 't': '7', 'z': '2'
    }

    obfuscated_string = ""

    for char in input_string:
        if char in obfuscation_map:
            obfuscated_string += obfuscation_map[char]
        else:
            obfuscated_string += char

    return obfuscated_string