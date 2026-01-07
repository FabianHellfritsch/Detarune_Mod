from Utils.Text import custom_font

class Popupnumber:
    def __init__(self, number, color, show_crit, effectiveness, enemy_side):
        self.number = number
        self.color = color
        self.show_crit = show_crit
        self.effectiveness = effectiveness
        self.enemy_side = enemy_side
        self.y = 0
        self.og_y = 0
        self.y_stop = False
        self.y_down = False
        self.x = 0
        try:
            text = custom_font.render(str(number)[:str(number).index(".")], True, color)
        except ValueError:
            text = custom_font.render(str(number), True, color)
        self.text = text
        self.delay = 4