# Example file showing a basic pygame "game loop"
import pygame
import sys
import time

import utils.transport
import utils.session
# pygame setup
pygame.init()
WIDTH = 1280
LENGTH = 720
screen = pygame.display.set_mode((WIDTH, LENGTH))
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")
    # RENDER YOUR GAME HERE
    # Dibujar un cuadrado en el centro de la pantalla


    # flip() the display to put your work on screen
    pygame.display.flip()
    
    #FPS limit

    x = WIDTH // 2
    y = LENGTH // 2
    velocidad = 5 
    vel_x = velocidad
    vel_y = 0
    
    snake = pygame.draw.rect(screen, "red", (x, y, 10, 10))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:       # <<-- HERE use event.type
                if event.key == pygame.K_a:   # izquierda
                    vel_x = -velocidad
                    vel_y = 0
                elif event.key == pygame.K_d: # derecha
                    vel_x = velocidad
                    vel_y = 0
                elif event.key == pygame.K_w: # arriba
                    vel_x = 0
                    vel_y = -velocidad
                elif event.key == pygame.K_s: # abajo
                    vel_x = 0
                    vel_y = velocidad

        x += vel_x
        y += vel_y
        screen.fill("black")                                     # erase old rectangle
        player = pygame.draw.rect(screen, "red", (x,y,10,10))    # draw new rectangle
        pygame.display.update()
        clock.tick(60)  # limits FPS to 60