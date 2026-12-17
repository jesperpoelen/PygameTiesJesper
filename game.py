import pygame

pygame.init()

breedte = 800
hoogte = 600
scherm = pygame.display.set_mode((breedte, hoogte))

speler_x = 100
speler_y = 100
snelheid = 5

pygame.display.set_caption("Jump Adventure")

klok = pygame.time.Clock()

spel_actief = True

while spel_actief:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            spel_actief = False

    toetsen = pygame.key.get_pressed()

    if toetsen [pygame.K_LEFT]:
        speler_x -= snelheid
    if toetsen [pygame.K_RIGHT]:
        speler_x += snelheid
    if toetsen [pygame.K_UP]:
        speler_y -= snelheid
    if toetsen [pygame.K_DOWN]:
        speler_y += snelheid



    scherm.fill((135, 206, 235))

    pygame.draw.rect(scherm, (255, 0, 0), (speler_x, speler_y, 50, 50))

    pygame.display.update()

    klok.tick(60)

pygame.quit()
