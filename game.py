# Geimporteerde modules:
import pygame
# Classes:
"""
Hier maak je de classes aan die je in je spel gebruikt.
"""
# Losse functies:
"""
Hier maak je de losse functies aan die je in je spel gebruikt.
"""
# Hoofdcode:
"""
Hier staat de hoofdcode van je spel
"""
# pygame setup:
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
# Deze code zorgt ervoor dat je geschreven tekst kan gebruiken in je code:
pygame.font.init()
lettertype = pygame.font.SysFont('Arial', 30)
# Deze variabele geeft aan of de hoofdloop van de game door moet blijven lo(o)pen.
actief = True
# Hier maken we de startobjecten aan:
# Hoofdloop (Dit wordt ieder frame herhaald):
while actief:
 # Hieronder worden de events afgehandeld:
 for event in pygame.event.get():
  if event.type == pygame.QUIT: # pygame.QUIT betekent dat de gebruiker op het kruisje heeft gedrukt om het venster te sluiten.
   actief = False

 # Hieronder komt overige code die iedere frame wordt uitgevoerd:

 # Frame update code:
 screen.fill("white") # Zorgt ervoor dat het scherm elke frame wordt leeggemaakt (met een witte achtergrond)
 # Hieronder komt de code die zorgt dat je objecten getekend worden op hetscherm:

 # flip() zorgt ervoor dat alles wat je tot nu toe hebt getekend zichtbaar wordt:
 pygame.display.flip()
 clock.tick(60) # beperkt FPS tot 60