
import pygame

pygame.init()

# Scherm
breedte = 800
hoogte = 600
scherm = pygame.display.set_mode((breedte, hoogte))
pygame.display.set_caption("Jump Adventure")

klok = pygame.time.Clock()

# Achtergrond afbeeldingen
grond = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/images.jpeg"
).convert_alpha()

lucht = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/cave/cave-1-sky.png"
).convert()

verweg = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/cave/cave-2-far.png"
).convert_alpha()

midden = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/cave/cave-3-middle.png"
).convert_alpha()

dichtbij = pygame.image.load(
    "assets/spritepilot-backgrounds-cave/cave/cave-4-near.png"
).convert_alpha()

# Achtergrond schalen
lucht = pygame.transform.scale(lucht, (800, 600))
verweg = pygame.transform.scale(verweg, (800, 600))
midden = pygame.transform.scale(midden, (800, 600))
dichtbij = pygame.transform.scale(dichtbij, (800, 600))

# Grond schalen
grond = pygame.transform.scale(grond, (800, 150))


# Spritesheet inladen
def laad_spritesheet(pad, aantal_frames):
    afbeelding = pygame.image.load(pad).convert_alpha()

    frame_breedte = afbeelding.get_width() // aantal_frames
    frame_hoogte = afbeelding.get_height()

    frames = []

    for i in range(aantal_frames):
        frame = afbeelding.subsurface(
            (i * frame_breedte, 0, frame_breedte, frame_hoogte)
        ).copy()

        frame = pygame.transform.scale(frame, (90, 110))
        frames.append(frame)

    return frames

import os

mapnaam = "assets/male_hero_free/individual_sheets"

print(os.listdir(mapnaam))

# Animaties
idle_animatie = laad_spritesheet(
    "assets/male_hero_free/individual_sheets/male_hero-idle.png",
    4
)

run_animatie = laad_spritesheet(
    "assets/male_hero_free/individual_sheets/male_hero-run.png",
    6
)

jump_animatie = laad_spritesheet(
    "assets/male_hero_free/individual_sheets/male_hero-jump.png",
    4
)


# Wereld
wereld_breedte = 2500

# Grond
grond_y = 530
grond_hoogte = 100

# Speler
speler_x = 100
speler_breedte = 50
speler_hoogte = 60
speler_y = grond_y - speler_hoogte

snelheid = 5
zwaartekracht = 0.6
sprongkracht = -12
verticale_snelheid = 0

op_grond = False

# Camera
camera_x = 0

# Animatie instellingen
huidige_animatie = idle_animatie
animatie_frame = 0
animatie_timer = 0
animatie_snelheid = 100


# Parallax achtergrond
def teken_parallax(afbeelding, snelheid):
    breedte_afbeelding = afbeelding.get_width()

    x = -(camera_x * snelheid) % breedte_afbeelding

    scherm.blit(afbeelding, (x - breedte_afbeelding, 0))
    scherm.blit(afbeelding, (x, 0))
    scherm.blit(afbeelding, (x + breedte_afbeelding, 0))


def teken_achtergrond():
    teken_parallax(lucht, 0)
    teken_parallax(verweg, 0.2)
    teken_parallax(midden, 0.5)
    teken_parallax(dichtbij, 1.0)


# Hoofdloop
spel_actief = True

while spel_actief:

    # Tijd bijhouden
    dt = klok.tick(60)

    # Gebeurtenissen
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            spel_actief = False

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

    # Animatie kiezen
    if not op_grond:
        nieuwe_animatie = jump_animatie
    elif toetsen[pygame.K_LEFT] or toetsen[pygame.K_RIGHT]:
        nieuwe_animatie = run_animatie
    else:
        nieuwe_animatie = idle_animatie

    # Animatie resetten bij verandering
    if nieuwe_animatie != huidige_animatie:
        huidige_animatie = nieuwe_animatie
        animatie_frame = 0
        animatie_timer = 0

    # Animatie afspelen
    animatie_timer += dt

    if animatie_timer >= animatie_snelheid:
        animatie_frame += 1
        animatie_timer = 0

        if animatie_frame >= len(huidige_animatie):
            animatie_frame = 0

    # Camera
    camera_x = speler_x - breedte // 2
    camera_x = max(0, min(camera_x, wereld_breedte - breedte))

    # Achtergrond tekenen
    teken_achtergrond()

    # Grond tekenen
    grond_breedte = grond.get_width()

    for x in range(0, wereld_breedte, grond_breedte):
        scherm.blit(grond, (x - camera_x, grond_y))

    # Speler tekenen
    scherm.blit(
        huidige_animatie[animatie_frame],
        (speler_x - camera_x, speler_y)
    )

    pygame.display.update()


pygame.quit()