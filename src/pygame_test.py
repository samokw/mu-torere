# Example file showing a basic pygame "game loop"
import time

import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
running = True
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
FRAME_RATE_SECONDS = 0.02
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    pygame.draw.circle(screen, "red", player_pos, 40)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * FRAME_RATE_SECONDS
    if keys[pygame.K_s]:
        player_pos.y += 300 * FRAME_RATE_SECONDS
    if keys[pygame.K_a]:
        player_pos.x -= 300 * FRAME_RATE_SECONDS
    if keys[pygame.K_d]:
        player_pos.x += 300 * FRAME_RATE_SECONDS

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    time.sleep(FRAME_RATE_SECONDS)

pygame.quit()
