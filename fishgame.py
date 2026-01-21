import pygame
import time
import random
import math

pygame.init()

width = 800
height = 600
gameDisplay = pygame.display.set_mode((width, height))
pygame.display.set_caption('Fish Hook')

fishIcon = pygame.image.load("fishIcon.png")
pygame.display.set_icon(fishIcon)

black = (0,0,0)
white = (255,255,255)
red = (255,0,0)
green = (0,200,0)
bright_red = (255,50,50)
bright_green = (0,255,0)
block_color = (53,115,255)

clock = pygame.time.Clock()
pause = False

crash_sound = pygame.mixer.Sound("crash.mp3")

fishimg = pygame.image.load("fish.png").convert_alpha()
fishimg = pygame.transform.rotate(fishimg, 90)
target_width = 90
scale_ratio = target_width / fishimg.get_width()
target_height = int(fishimg.get_height() * scale_ratio)
fishimg = pygame.transform.scale(fishimg, (target_width, target_height))
fish_width = fishimg.get_width()
fish_height = fishimg.get_height()

def text_object(text, font, color):
    surface = font.render(text, True, color)
    return surface, surface.get_rect()

def fish(x, y):
    gameDisplay.blit(fishimg, (x, y))

def things_dodged(count):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Dodged: " + str(count), True, black)
    gameDisplay.blit(text, (0, 0))

def button(msg, x, y, w, h, ic, ac, action=None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x+w > mouse[0] > x and y+h > mouse[1] > y:
        pygame.draw.rect(gameDisplay, ac, (x,y,w,h))
        if click[0] == 1 and action:
            action()
    else:
        pygame.draw.rect(gameDisplay, ic, (x,y,w,h))
    smallText = pygame.font.Font("freesansbold.ttf", 20)
    textSurf, textRect = text_object(msg, smallText, white)
    textRect.center = (x+w//2, y+h//2)
    gameDisplay.blit(textSurf, textRect)

def draw_hook(x, y):
    pygame.draw.circle(gameDisplay, black, (x, y), 8, 4)
    pygame.draw.line(gameDisplay, black, (x, y+8), (x, y+85), 4)
    arc_rect = pygame.Rect(x-32, y+80, 64, 64)
    pygame.draw.arc(gameDisplay, black, arc_rect, math.pi, 2.15*math.pi, 4)

def unpause():
    global pause
    pygame.mixer.music.unpause()
    pause = False

def paused():
    global pause
    pygame.mixer.music.pause()
    while pause:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        gameDisplay.fill(white)
        largeText = pygame.font.SysFont("comicsansms", 80)
        textSurf, textRect = text_object("Paused", largeText, black)
        textRect.center = (width//2, height//2)
        gameDisplay.blit(textSurf, textRect)
        button("Continue", 150, 450, 120, 50, green, bright_green, unpause)
        button("Quit", 530, 450, 120, 50, red, bright_red, pygame.quit)
        pygame.display.update()
        clock.tick(15)

def crash():
    pygame.mixer.music.stop()
    pygame.mixer.Sound.play(crash_sound)
    crashed = True
    while crashed:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        gameDisplay.fill(white)
        largeText = pygame.font.SysFont("comicsansms", 80)
        textSurf, textRect = text_object("You Crashed", largeText, black)
        textRect.center = (width//2, height//2 - 100)
        gameDisplay.blit(textSurf, textRect)
        button("Play Again", 150, 450, 140, 50, green, bright_green, game_loop)
        button("Quit", 510, 450, 140, 50, red, bright_red, pygame.quit)
        pygame.display.update()
        clock.tick(15)

def game_intro():
    intro = True
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                intro = False
        gameDisplay.fill(black)
        largeText = pygame.font.Font("freesansbold.ttf", 80)
        textSurf, textRect = text_object("Fish Hook", largeText, white)
        textRect.center = (width//2, height//2 - 100)
        gameDisplay.blit(textSurf, textRect)
        button("GO!", 150, 450, 120, 50, green, bright_green, game_loop)
        button("Quit", 530, 450, 120, 50, red, bright_red, pygame.quit)
        pygame.display.update()
        clock.tick(15)

def game_loop():
    global pause
    pause = False
    pygame.mixer.music.load("jazz.mp3")
    pygame.mixer.music.play(-1)

    x = int(width * 0.45)
    y = int(height * 0.8)
    x_change = 0

    hook_x = random.randrange(0, width)
    hook_y = -600
    hook_speed = 7

    dodged = 0

    while True:
        while pause:
            paused()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -5
                elif event.key == pygame.K_RIGHT:
                    x_change = 5
                elif event.key == pygame.K_p:
                    pause = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    x_change = 0

        x += x_change
        gameDisplay.fill(white)

        draw_hook(hook_x + 50, hook_y)
        hook_y += hook_speed

        fish(x, y)
        things_dodged(dodged)

        if x < 0 or x > width - fish_width:
            crash()

        if hook_y > height:
            hook_y = -100
            hook_x = random.randrange(0, width)
            dodged += 1
            hook_speed += 1

        if y < hook_y + 115:
            if x + fish_width > hook_x and x < hook_x + 64:
                crash()

        pygame.display.update()
        clock.tick(60)

game_intro()
game_loop()
pygame.quit()
