
import pygame
import sys

pygame.init()


# ==================================================
# SCHERM EN BASISINSTELLINGEN
# ==================================================

breedte = 800
hoogte = 600

scherm = pygame.display.set_mode((breedte, hoogte))
pygame.display.set_caption("Jump Adventure")



klok = pygame.time.Clock()


# ==================================================
# AFBEELDINGEN INLADEN
# ==================================================

# Achtergrond
grond = pygame.image.load(
    "assets/Achtergrond/Parallax/Grond.jpeg"
).convert_alpha()

lucht = pygame.image.load(
    "assets/Achtergrond/Parallax/cave-1-sky.png"
).convert()

verweg = pygame.image.load(
    "assets/Achtergrond/Parallax/cave-2-far.png"
).convert_alpha()

midden = pygame.image.load(
    "assets/Achtergrond/Parallax/cave-3-middle.png"
).convert_alpha()

dichtbij = pygame.image.load(
    "assets/Achtergrond/Parallax/cave-4-near.png"
).convert_alpha()


# ==================================================
# AFBEELDINGEN AANPASSEN
# ==================================================

# Achtergrond schalen
lucht = pygame.transform.scale(lucht, (800, 600))
verweg = pygame.transform.scale(verweg, (800, 600))
midden = pygame.transform.scale(midden, (800, 600))
dichtbij = pygame.transform.scale(dichtbij, (800, 600))

# Grond schalen
grond = pygame.transform.scale(grond, (800, 150))


# ==================================================
# SPRITESHEET EN ANIMATIES
# ==================================================

# Spritesheet opdelen in losse frames
def laad_spritesheet(pad, aantal_frames):

    afbeelding = pygame.image.load(pad).convert_alpha()

    frame_breedte = afbeelding.get_width() // aantal_frames
    frame_hoogte = afbeelding.get_height()

    frames = []

    for i in range(aantal_frames):

        frame = afbeelding.subsurface(
            (i * frame_breedte, 0, frame_breedte, frame_hoogte)
        ).copy()

        frame = pygame.transform.scale(frame, (300, 300))
        frames.append(frame)

    return frames


# Animaties inladen
idle_animatie = laad_spritesheet(
    "assets/Character/Animaties_Character/male_hero-idle.png",
    10
)

run_animatie = laad_spritesheet(
    "assets/Character/Animaties_Character/male_hero-run.png",
    10
)

jump_animatie = laad_spritesheet(
    "assets/Character/Animaties_Character/male_hero-jump.png",
    6
)


# ==================================================
# WERELD EN GROND
# ==================================================

wereld_breedte = 2500

grond_y = 530
grond_hoogte = 100


# ==================================================
# SPELER INSTELLINGEN
# ==================================================

# Positie en grootte
speler_x = 100
speler_breedte = 300
speler_hoogte = 300
speler_y = grond_y - speler_hoogte

# Beweging
snelheid = 5
zwaartekracht = 0.6
sprongkracht = -12
verticale_snelheid = 0

# Status
op_grond = False
kijkt_rechts = True


# ==================================================
# CAMERA INSTELLINGEN
# ==================================================

camera_x = 0


# ==================================================
# ANIMATIE INSTELLINGEN
# ==================================================

huidige_animatie = idle_animatie

animatie_frame = 0
animatie_timer = 0
animatie_snelheid = 150

# ==================================================
# GELUIDEN 
# ==================================================

#bron "muziek.mp3": OpenGameArt.org - "Medieval Autumn" van Eldritch Grim
#bron "wind1.wav": OpenGameArt.org - "wind1" van Luke.RUSTLTD
muziek1 = pygame.mixer.Sound("assets/geluiden/muziek.mp3") 
muziek2 = pygame.mixer.Sound("assets/geluiden/wind1.wav")

muziek1.set_volume(0.1)
muziek2.set_volume(0.4)
muziek1.play(-1)
muziek2.play(-1)

# ==================================================
# FUNCTIES VOOR DE ACHTERGROND 
# ==================================================

# Parallax achtergrond tekenen
def teken_parallax(afbeelding, snelheid):

    breedte_afbeelding = afbeelding.get_width()

    x = -(camera_x * snelheid) % breedte_afbeelding

    scherm.blit(afbeelding, (x - breedte_afbeelding, 0))
    scherm.blit(afbeelding, (x, 0))
    scherm.blit(afbeelding, (x + breedte_afbeelding, 0))


# Alle achtergrondlagen tekenen
def teken_achtergrond():

    teken_parallax(lucht, 0)
    teken_parallax(verweg, 0.2)
    teken_parallax(midden, 0.5)
    teken_parallax(dichtbij, 1.0)

titel_font = pygame.font.Font(None, 80)
start_font = pygame.font.Font(None, 40)
spel_status = "START"
#=====================================================
# HEADLOOP
#=====================================================
spel_actief = True

while spel_actief:

    # Tijd bijhouden
    dt = klok.tick(60)

    #=====================================================
    # GEBEURTENISSEN
    #=====================================================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            spel_actief = False

        if event.type == pygame.KEYDOWN:
            # Start het spel vanaf het startscherm
            if spel_status == "START":
                if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    spel_status = "SPELEN"

            # Springen met spatie tijdens het spelen
            elif spel_status == "SPELEN":
                if event.key == pygame.K_SPACE and op_grond:
                    verticale_snelheid = sprongkracht
                    op_grond = False

    #=====================================================
    # STARTSCHERM LOGICA & TEKENEN
    #=====================================================
    if spel_status == "START":
        teken_achtergrond()

        # Tekst maken 
        titel_tekst = titel_font.render("JUMP ADVENTURE", False, (255, 215, 0))
        start_tekst = start_font.render("Druk op SPATIE om te starten", False, (255, 255, 255))

        # Tekst centreren
        titel_rect = titel_tekst.get_rect(center=(breedte // 2, hoogte // 3))
        start_rect = start_tekst.get_rect(center=(breedte // 2, hoogte // 2 + 40))

        scherm.blit(titel_tekst, titel_rect)
        
        # Laat de start-tekst knipperen elke 5 seconde
        if (pygame.time.get_ticks() // 500) % 2 == 0:
            scherm.blit(start_tekst, start_rect)

    #=====================================================
    # SPEL LOGICA & TEKENEN
    #=====================================================
    elif spel_status == "SPELEN":
        # beweging kiezen
        toetsen = pygame.key.get_pressed()

        if toetsen[pygame.K_a]:
            speler_x -= snelheid
            kijkt_rechts = False

        if toetsen[pygame.K_d]:
            speler_x += snelheid
            kijkt_rechts = True

        # Binnen de wereld blijven
        speler_x = max(0, min(speler_x, wereld_breedte - speler_breedte))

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
        elif toetsen[pygame.K_a] or toetsen[pygame.K_d]:
            nieuwe_animatie = run_animatie
        else:
            nieuwe_animatie = idle_animatie

        if nieuwe_animatie != huidige_animatie:
            huidige_animatie = nieuwe_animatie
            animatie_frame = 0
            animatie_timer = 0

        animatie_timer += dt
        if animatie_timer >= animatie_snelheid:
            animatie_frame = (animatie_frame + 1) % len(huidige_animatie)
            animatie_timer = 0

        # Camera bewegen
        camera_x = max(0, min(speler_x - breedte // 2, wereld_breedte - breedte))

        # Alles tekenen
        teken_achtergrond()

        grond_breedte = grond.get_width()
        for x in range(0, wereld_breedte, grond_breedte):
            scherm.blit(grond, (x - camera_x, grond_y))

        speler_frame = huidige_animatie[animatie_frame]
        if not kijkt_rechts:
            speler_frame = pygame.transform.flip(speler_frame, True, False)

        scherm.blit(speler_frame, (speler_x - camera_x, speler_y + 110))

    # Scherm verversen (altijd uitvoeren, zowel op startscherm als tijdens spel)
    pygame.display.update()

# Spel afsluiten 
pygame.quit()
