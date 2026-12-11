import pygame
from enum import StrEnum


class Color:
    BACKGROUND = pygame.Color(0, 0, 0)
    WALL = pygame.Color(33, 33, 255)
    PATTERN = pygame.Color(255, 0, 255)
    PAC_GUMS = pygame.Color(255, 184, 174)

    PACMAN = pygame.Color(255, 255, 0)

    GREEN = pygame.Color(0, 255, 0)
    RED = pygame.Color(255, 0, 0)
    WHITE = pygame.Color(255, 255, 255)


class GhostColor(StrEnum):
    CLYDE = "ORANGE"
    BLINKY = "RED"
    PINKY = "PINK"
    INKY = "CYAN"
