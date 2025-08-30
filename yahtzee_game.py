import pygame
import random
from collections import Counter

class Dice:
    images = []

    def __init__(self):
        self.selected = False
        self.value = random.randint(1, 6)
        self.rect = pygame.Rect(0, 0, 0, 0)

    @classmethod
    def load_image(cls):
        cls.images = [pygame.image.load(f'img/dice_{i}.png') for i in ['one', 'two', 'three', 'four', 'five', 'six']]


    def roll(self):
        self.value = random.randint(1, 6)

    def draw(self, sc, x, y):
        self.rect = self.images[self.value - 1].get_rect(topleft=(x, y))
        sc.blit(self.images[self.value-1], (x, y))

    def toggle(self):
        self.selected = not self.selected



class DiceManager:
    selected_buf = []

    def __init__(self):
        Dice.load_image()
        self.dice_kit = [Dice() for _ in range(5)]

    def roll_all(self):
        for cube in self.dice_kit:
            cube.roll()

    def roll_unselected(self):
        for dice in self.dice_kit:
            if not dice.selected:
                dice.roll()

    def draw_all(self, sc):
        for i, dice in enumerate(self.dice_kit, start=0):
            if not dice.selected:
                dice.draw(sc, 130 + 140 * i, 190)
            else:
                dice.draw(sc, 130 + 140 * i, 550)


    def collision_rect(self, pos):
        for dice in self.dice_kit:
            if dice.rect.collidepoint(pos):
                if dice.selected:
                    self.selected_buf.remove(dice)
                else:
                    self.selected_buf.append(dice)
                dice.toggle()

class ScoreTable:
    def __init__(self):
        self.rect = pygame.Rect((840,0,440,720))

    def draw(self, sc, color):
        pygame.draw.rect(sc, color, self.rect)

    def draw_upper_section(self):
        pass

    def draw_lower_section(self):
        pass

    def draw_total(self):
        pass

    def draw_row(self):
        pass

    def draw_cell(self, x1, y1, x2, y2):
        rect = pygame.Rect((x1, y1, x2, y2))

class CombinationChecker:
    def __init__(self):
        pass

    def sum_dice(self, dice_kit):
        sum_d = 0
        for dice in dice_kit:
            sum_d += dice.value

        return sum_d

    def find_three_of_a_kind(self, dice_kit): 
        cnt = Counter(i.value for i in dice_kit)

        for value, count in cnt.items():
            return value, value * count

        return None, 0

    def check_three_of_a_kind(self, dice_kit):
        value_dice_kit = [i.value for i in dice_kit]
        cnt = Counter(value_dice_kit)
        if any(count >= 3 for count in cnt.values()):
            return True, sum(value_dice_kit)
        return False, 0


    def check_four_of_a_kind(self, dice_kit):
        value_dice_kit = [i.value for i in dice_kit]
        cnt = Counter(value_dice_kit)
        if any(count >= 4 for count in cnt.values()):
            return True, sum(value_dice_kit)
        return False, 0

    def check_full_house(self, dice_kit):
        value_dice_kit = [i.value for i in dice_kit]
        cnt = Counter(value_dice_kit)
        if sorted(cnt.values()) == [2, 3]:
            return True, 25

        return False, 0


    def check_small_straight(self, dice_kit):
        pass


    def check_large_straight(self, dice_kit):
        pass


    def check_poker(self, dice_kit):
        cnt = Counter(i.value for i in dice_kit)

        for value, count in cnt.items():
            if count == 5:
                return True, 50

        return False, 0





class Player:
    def __init__(self):
        pass

class GameManager:
    def __init__(self):
        pass


GREEN = (200, 255, 200)
YELLOW = (220, 200, 0)
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
screen = pygame.display.set_mode((1280,720))
right_table = pygame.Rect(960, 0, 320, 720)
top = pygame.Rect(0, 540, 960, 180)

background = pygame.Rect(0, 0, 960, 540)
middle = pygame.Rect(120, 180, 720, 360)
pygame.init()
pygame.font.init()
my_font = pygame.font.SysFont('Comic Sans MS', 30)
text_surface = my_font.render('Some Text', False, (0, 0, 0))

dm = DiceManager()
st = ScoreTable()
cc = CombinationChecker()

button_rect = pygame.Rect(200, 700, 50, 50)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                dm.collision_rect(pygame.mouse.get_pos())
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                dm.roll_unselected()

    pygame.draw.rect(screen, GREEN, right_table)
    pygame.draw.rect(screen, YELLOW, top)
    pygame.draw.rect(screen, WHITE, background)
    pygame.draw.rect(screen, BROWN, middle)
    st.draw(screen, GREEN)
    pygame.draw.rect(screen, GREEN, button_rect)

    dm.draw_all(screen)
    num, score = cc.check_full_house(dm.selected_buf)
    screen.blit(my_font.render(str(score), False, (0, 0, 0)), (0,0))
    pygame.display.flip()


