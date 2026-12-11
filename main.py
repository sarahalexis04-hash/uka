import pygame

pygame.init()

# 1. Crée une fenêtre de 800 x 600 pixels
screen =pygame.display.set_mode ((800, 600))

pygame.display.set_caption("Uka")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Remplis l'écran avec une couleur (RVB), au choix
    screen.fill((15, 30, 40))

    pygame.display.flip()

pygame.quit()
