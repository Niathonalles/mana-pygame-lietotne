import pygame

pygame.init()

PLATUMS = 500
AUGSTUMS = 500
FONS = (135, 206, 235)
GROZA_KRASA = (139, 69, 19)
ATRUMS = 7

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Ābolu ķērājs")
pulkstenis = pygame.time.Clock()

grozs = pygame.Rect(210, 440, 80, 30)

darbojas = True
while darbojas:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] and grozs.left > 0:
        grozs.x -= ATRUMS
    if taustini[pygame.K_RIGHT] and grozs.right < PLATUMS:
        grozs.x += ATRUMS

    ekrans.fill(FONS)
    pygame.draw.rect(ekrans, GROZA_KRASA, grozs)

    pygame.display.flip()
    pulkstenis.tick(60)

import pygame
import random  # <--- JAUNS

ABOLA_KRASA = (220, 30, 30)  # <--- JAUNS
ABOLA_ATRUMS = 5  # <--- JAUNS

    # Ābola krišana <--- JAUNS
    abols.y += ABOLA_ATRUMS

    ekrans.fill(FONS)
    pygame.draw.rect(ekrans, GROZA_KRASA, grozs)
    pygame.draw.ellipse(ekrans, ABOLA_KRASA, abols)  # <--- JAUNS

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
