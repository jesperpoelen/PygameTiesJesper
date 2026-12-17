
import pygame

pygame.init()

scherm = pygame.display.set_mode((1024, 1024))
pygame.display.set_caption("Tileset Viewer")

tileset = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/mainlev_build.png"
).convert_alpha()

actief = True

while actief:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            actief = False

    scherm.fill((40, 40, 40))
    scherm.blit(tileset, (0, 0))

    pygame.display.update()

pygame.quit()
