import pygame

pygame.init()

breedte = 800
hoogte = 600
scherm = pygame.display.set_mode((breedte, hoogte))

pygame.display.set_caption("Jump Adventure")

klok = pygame.time.Clock()

spel_actief = True

while spel_actief:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            spel_actief = False

    scherm.fill((135, 206, 235))

    pygame.display.update()

    klok.tick(60)

pygame.quit()
