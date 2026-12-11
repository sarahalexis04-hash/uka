import pygame

pygame.init()

LARGEUR, HAUTEUR = 800, 600
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Uka")
clock = pygame.time.Clock()

# Uka (provisoire) : un rectangle x=100, y=300, 50 px de large, 50 de haut
uka = pygame.Rect(100, 300, 50, 50)
VITESSE = 5  # pixels par image

running = True
while running:
    # 1. ÉVÉNEMENTS : on écoute le clavier, la souris, la croix...
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. MISE À JOUR : on modifie la position selon les touches enfoncées
    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT]:
        uka.x -= VITESSE
    if touches[pygame.K_RIGHT]:
        uka.x += VITESSE
    if touches[pygame.K_UP]:
        uka.y -= VITESSE
    if touches[pygame.K_DOWN]:
        uka.y += VITESSE

    # Empêche Uka de sortir de la fenêtre
    uka.clamp_ip(screen.get_rect())

    # 3. DESSIN : on efface tout, puis on redessine
    screen.fill((30, 30, 60))
    pygame.draw.rect(screen, (255, 160, 60), uka)
    pygame.display.flip()

    # Limite le jeu à 60 images par seconde
    clock.tick(60)

pygame.quit()