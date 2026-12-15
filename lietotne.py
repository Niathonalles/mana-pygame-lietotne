import pygame
import random

pygame.init()

PLATUMS = 500
AUGSTUMS = 500
FONS = (135, 206, 235)      # Gaiši zilas debesis (R, G, B)
GROZA_KRASA = (139, 69, 19)  # Brūns grozs
ABOLA_KRASA = (220, 30, 30)  # Sarkans ābols
TEKSTA_KRASA = (20, 20, 20)  # Tumšs teksts
ATRUMS = 7                   # Groza kustības ātrums
ABOLA_ATRUMS = 5             # Ābola krišanas ātrums

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Ābolu ķērājs v1.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 44, bold=True)# Fonts priekš GAME OVER

abola_bilde = pygame.image.load("abols.png").convert_alpha()
abola_bilde = pygame.transform.scale(abola_bilde, (25, 25))

grozs = pygame.Rect(210, 440, 80, 30)
abols = pygame.Rect(random.randint(20, PLATUMS - 45), 0, 25, 25)
punkti = 0
spele_beigusies = False      # Seko līdzi, vai spēle vēl notiek

darbojas = True
while darbojas:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

        if notikums.type == pygame.KEYDOWN and spele_beigusies:
            if notikums.key == pygame.K_SPACE:
                spele_beigusies = False
                punkti = 0
                grozs.x = 210
                abols.x = random.randint(20, PLATUMS - 45)
                abols.y = 0

    if not spele_beigusies:
        taustini = pygame.key.get_pressed()
        if taustini[pygame.K_LEFT] and grozs.left > 0:
            grozs.x -= ATRUMS
        if taustini[pygame.K_RIGHT] and grozs.right < PLATUMS:
            grozs.x += ATRUMS
        abols.y += ABOLA_ATRUMS

        if grozs.colliderect(abols):
            punkti += 1
            abols.x = random.randint(20, PLATUMS - 45)
            abols.y = 0

        if abols.top > AUGSTUMS:
            spele_beigusies = True 
    ekrans.fill(FONS)
    pygame.draw.rect(ekrans, GROZA_KRASA, grozs)
    ekrans.blit(abola_bilde, abols)

    teksts1 = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)
    teksts2 = fonts.render("Kustini groziņu ar labo un kreiso bultiņu!", True, TEKSTA_KRASA)
    ekrans.blit(teksts1, (15, 15))
    ekrans.blit(teksts2, (15, 50))

    if spele_beigusies:
        beigu_teksts = lielais_fonts.render("GAME OVER!", True, ABOLA_KRASA)
        punktu_teksts = fonts.render(f"Tavi punkti: {punkti}", True, TEKSTA_KRASA)
        restart_teksts = fonts.render("Spied SPACE, lai spēlētu vēlreiz", True, TEKSTA_KRASA)

        ekrans.blit(beigu_teksts, (PLATUMS // 2 - beigu_teksts.get_width() // 2, 170))
        ekrans.blit(punktu_teksts, (PLATUMS // 2 - punktu_teksts.get_width() // 2, 230))
        ekrans.blit(restart_teksts, (PLATUMS // 2 - restart_teksts.get_width() // 2, 270))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()      
