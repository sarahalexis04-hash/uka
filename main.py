import pygame

pygame.init()

LARGEUR, HAUTEUR = 800, 600
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Uka")
clock = pygame.time.Clock()
police = pygame.font.Font(None, 36)

# Réglages de la physique
VITESSE = 5
GRAVITE = 0.6
FORCE_SAUT = -13

# Plateformes : (x, y, largeur, hauteur)
plateformes = [
    pygame.Rect(0, 550, 800, 50),
    pygame.Rect(200, 450, 150, 20),
    pygame.Rect(450, 350, 150, 20),
    pygame.Rect(150, 250, 120, 20),
]

# Positions de départ, pour pouvoir recommencer le niveau
DEPART = (100, 300)
POSITIONS_CROQUETTES = [(260, 410), (510, 310), (190, 210), (650, 510)]
SORTIE = pygame.Rect(720, 490, 40, 60)


def nouvelle_partie():
    """Remet tout à zéro et renvoie l'état initial du niveau."""
    joueur = pygame.Rect(DEPART[0], DEPART[1], 50, 50)
    croquettes = [pygame.Rect(x, y, 20, 20) for x, y in POSITIONS_CROQUETTES]
    # Ennemi : un rectangle qui patrouille sur le sol
    ennemi = pygame.Rect(400, 510, 40, 40)
    return joueur, croquettes, ennemi


uka, croquettes, ennemi = nouvelle_partie()
vitesse_y = 0
au_sol = False
vitesse_ennemi = 2
score = 0
etat = "jeu"   # "jeu", "gagne" ou "perdu"

running = True
while running:
    # 1. ÉVÉNEMENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            uka, croquettes, ennemi = nouvelle_partie()
            vitesse_y = 0
            score = 0
            etat = "jeu"

    touches = pygame.key.get_pressed()

    # 2. MISE À JOUR (seulement si la partie est en cours)
    if etat == "jeu":
        # --- Horizontal ---
        dx = 0
        if touches[pygame.K_LEFT]:
            dx -= VITESSE
        if touches[pygame.K_RIGHT]:
            dx += VITESSE

        uka.x += dx
        for p in plateformes:
            if uka.colliderect(p):
                if dx > 0:
                    uka.right = p.left
                elif dx < 0:
                    uka.left = p.right
        uka.clamp_ip(screen.get_rect())

        # --- Saut ---
        if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and au_sol:
            vitesse_y = FORCE_SAUT

        # --- Vertical ---
        vitesse_y += GRAVITE
        uka.y += round(vitesse_y)

        au_sol = False
        for p in plateformes:
            if uka.colliderect(p):
                if vitesse_y > 0:
                    uka.bottom = p.top
                    au_sol = True
                elif vitesse_y < 0:
                    uka.top = p.bottom
                vitesse_y = 0

        # --- Ennemi : va-et-vient sur le sol ---
        ennemi.x += vitesse_ennemi
        if ennemi.left < 250 or ennemi.right > 700:
            vitesse_ennemi = -vitesse_ennemi

        # --- Croquettes : on garde seulement celles qu'on n'a pas touchées ---
        restantes = []
        for c in croquettes:
            if uka.colliderect(c):
                score += 1
            else:
                restantes.append(c)
        croquettes = restantes

        # --- Collision avec l'ennemi ---
        if uka.colliderect(ennemi):
            etat = "perdu"

        # --- Sortie : ouverte seulement quand toutes les croquettes sont prises ---
        if len(croquettes) == 0 and uka.colliderect(SORTIE):
            etat = "gagne"

    # 3. DESSIN
    screen.fill((30, 30, 60))
    for p in plateformes:
        pygame.draw.rect(screen, (90, 160, 90), p)
    for c in croquettes:
        pygame.draw.rect(screen, (230, 200, 80), c)
    couleur_sortie = (80, 200, 255) if len(croquettes) == 0 else (80, 80, 100)
    pygame.draw.rect(screen, couleur_sortie, SORTIE)
    pygame.draw.rect(screen, (200, 60, 60), ennemi)
    pygame.draw.rect(screen, (255, 160, 60), uka)

    texte = police.render(f"Croquettes : {score}", True, (255, 255, 255))
    screen.blit(texte, (10, 10))

    if etat == "gagne":
        msg = police.render("Niveau terminé ! (R pour rejouer)", True, (255, 255, 255))
        screen.blit(msg, (180, 280))
    elif etat == "perdu":
        msg = police.render("Aïe ! (R pour recommencer)", True, (255, 255, 255))
        screen.blit(msg, (220, 280))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()