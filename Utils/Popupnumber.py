from Classes.Popupnumber import Popupnumber
from Utils.Animation import crit_icon, not_very_effective_icon, very_effective_icon

buffered_pop_up_numbers = list()
pop_up_numbers = list()

def add_pop_up_number(number, color, show_crit = False, effectiveness=-1, enemy_side=False):
    global pop_up_numbers
    
    pop_up_number = Popupnumber(number, color, show_crit, effectiveness, enemy_side)
    pop_up_numbers.append(pop_up_number)

def add_buffered_pop_up_number(number, color, show_crit=False, effectiveness=-1, enemy_side=False):
    global buffered_pop_up_numbers
    
    pop_up_number = Popupnumber(number, color, show_crit, effectiveness, enemy_side)
    buffered_pop_up_numbers.append(pop_up_number)
    
def transfer_pop_up_numbers():
    global pop_up_numbers, buffered_pop_up_numbers
    
    pop_up_numbers.extend(buffered_pop_up_numbers)
    buffered_pop_up_numbers.clear()

def display_pop_up_numbers():
    from Spiel import enemy, enemy_hp_bar_center_x, hp_bar_top
    from Utils.Animation import show

    deletable_popupnumbers = []
    for pop_up_number in pop_up_numbers:
        if pop_up_number.enemy_side:
            show(pop_up_number.text, (enemy_hp_bar_center_x - enemy.hurt_animation.width / 2 - 50 + pop_up_number.x, hp_bar_top - enemy.hurt_animation.height - 10 + pop_up_number.y))
            if pop_up_number.show_crit:
                show(crit_icon, (enemy_hp_bar_center_x - enemy.hurt_animation.width / 2 + pop_up_number.x, hp_bar_top - enemy.hurt_animation.height - 10 + pop_up_number.y))
            if pop_up_number.effectiveness == 0:
                show(not_very_effective_icon, (enemy_hp_bar_center_x - enemy.hurt_animation.width / 2 + pop_up_number.x + (50 if pop_up_number.show_crit else 0), hp_bar_top - enemy.hurt_animation.height - 10 + pop_up_number.y))
            elif pop_up_number.effectiveness == 1:
                show(very_effective_icon, (enemy_hp_bar_center_x - enemy.hurt_animation.width / 2 + pop_up_number.x + (50 if pop_up_number.show_crit else 0), hp_bar_top - enemy.hurt_animation.height - 10 + pop_up_number.y))
        else:
            show(pop_up_number.text, (370, pop_up_number.y + 350))
            if pop_up_number.show_crit:
                show(crit_icon, (420, pop_up_number.y + 350))
            if pop_up_number.effectiveness == 0:
                show(not_very_effective_icon, (470 if pop_up_number.show_crit else 420, pop_up_number.y + 350))
            elif pop_up_number.effectiveness == 1:
                show(very_effective_icon, (470 if pop_up_number.show_crit else 420, pop_up_number.y + 350))

        if not pop_up_number.y_stop:
            if pop_up_number.y_down:
                pop_up_number.y -= 12
                if not pop_up_number.y > pop_up_number.og_y - 24:
                    pop_up_number.y_down = False
            else:
                pop_up_number.y += 12
                if pop_up_number.y >= pop_up_number.og_y:   
                    pop_up_number.y_stop = True   
        else:
            pop_up_number.delay -= 1

            if not pop_up_number.delay:
                deletable_popupnumbers.append(pop_up_number)

    for pop_up_number in deletable_popupnumbers:
        pop_up_numbers.remove(pop_up_number)