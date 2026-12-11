import pygame

pygame.init()

LARGEUR, HAUTEUR = 800, 600
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Uka")
clock = pygame.time.Clock()

# Réglages de la physique : à modifier pour changer la sensation du jeu
VITESSE = 5        # déplacement horizontal (pixels par image)
GRAVITE = 0.6      # accélération vers le bas, à chaque image
FORCE_SAUT = -13   # vitesse initiale du saut (négatif = vers le haut)

# Uka
uka = pygame.Rect(100, 300, 50, 50)
vitesse_y = 0      # vitesse verticale actuelle
au_sol = False     # Uka touche-t-elle une plateforme ?

# Plateformes : (x, y, largeur, hauteur)
plateformes = [
    pygame.Rect(0, 550, 800, 50),    # le sol
    pygame.Rect(200, 450, 150, 20),
    pygame.Rect(450, 350, 150, 20),
    pygame.Rect(150, 250, 120, 20),
]

running = True
while running:
    # 1. ÉVÉNEMENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    touches = pygame.key.get_pressed()

    # 2. MISE À JOUR

    # --- Mouvement horizontal ---
    dx = 0
    if touches[pygame.K_LEFT]:
        dx -= VITESSE
    if touches[pygame.K_RIGHT]:
        dx += VITESSE

    uka.x += dx
    for p in plateformes:
        if uka.colliderect(p):
            if dx > 0:           # on allait à droite : on se cale contre le côté gauche
                uka.right = p.left
            elif dx < 0:         # on allait à gauche
                uka.left = p.right

    # --- Saut (seulement si on est au sol) ---
    if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and au_sol:
        vitesse_y = FORCE_SAUT

    # --- Mouvement vertical : la gravité accélère la chute ---
    vitesse_y += GRAVITE
    uka.y += round(vitesse_y)

    au_sol = False
    for p in plateformes:
        if uka.colliderect(p):
            if vitesse_y > 0:    # on tombait : on atterrit sur la plateforme
                uka.bottom = p.top
                au_sol = True
            elif vitesse_y < 0:  # on montait : on se cogne la tête
                uka.top = p.bottom
            vitesse_y = 0

    # 3. DESSIN
    screen.fill((30, 30, 60))
    for p in plateformes:
        pygame.draw.rect(screen, (90, 160, 90), p)
    pygame.draw.rect(screen, (255, 160, 60), uka)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()