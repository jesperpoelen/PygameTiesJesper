import pygame

pygame.init()

# Scherm
breedte = 800
hoogte = 600
scherm = pygame.display.set_mode((breedte, hoogte))
pygame.display.set_caption("Jump Adventure")

klok = pygame.time.Clock()

# Wereld
wereld_breedte = 2500

# Grond
grond_y = 500
grond_hoogte = 100

# Speler
speler_x = 100
speler_y = 400
speler_breedte = 40
speler_hoogte = 60

snelheid = 5
zwaartekracht = 0.6
sprongkracht = -12
verticale_snelheid = 0

op_grond = False

# Camera
camera_x = 0

spel_actief = True

while spel_actief:

    # Gebeurtenissen
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            spel_actief = False

        # Springen met spatie
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and op_grond:
                verticale_snelheid = sprongkracht
                op_grond = False

    # Toetsen controleren
    toetsen = pygame.key.get_pressed()

    if toetsen[pygame.K_LEFT]:
        speler_x -= snelheid

    if toetsen[pygame.K_RIGHT]:
        speler_x += snelheid

    # Binnen de wereld blijven
    if speler_x < 0:
        speler_x = 0

    if speler_x > wereld_breedte - speler_breedte:
        speler_x = wereld_breedte - speler_breedte

    # Zwaartekracht
    verticale_snelheid += zwaartekracht
    speler_y += verticale_snelheid

    # Botsing met de grond
    if speler_y + speler_hoogte >= grond_y:
        speler_y = grond_y - speler_hoogte
        verticale_snelheid = 0
        op_grond = True

    # Camera laten volgen
    camera_x = speler_x - breedte // 2

    if camera_x < 0:
        camera_x = 0

    if camera_x > wereld_breedte - breedte:
        camera_x = wereld_breedte - breedte

    # Achtergrond
    scherm.fill((135, 206, 235))

    # Grond tekenen
    pygame.draw.rect(
        scherm, (70, 170, 70),
        (-camera_x, grond_y, wereld_breedte, grond_hoogte)
    )

    # Rand om de grond
    pygame.draw.rect(
        scherm, (30, 80, 30),
        (-camera_x, grond_y, wereld_breedte, grond_hoogte),
        5
    )

    # Speler tekenen
    pygame.draw.rect(
        scherm, (255, 0, 0),
        (speler_x - camera_x, speler_y,
         speler_breedte, speler_hoogte)
    )

    pygame.display.update()
    klok.tick(60)

pygame.quit()
